"""Run the frozen prompt benchmark against a local Ollama chat API."""

from __future__ import annotations

import argparse
import json
import sys
import tempfile
import time
import urllib.error
import urllib.request
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from .blueprint import load_blueprint


ROOT = Path(__file__).resolve().parent.parent
PROMPT_DIR = ROOT / "benchmarks" / "prompts"
DEFAULT_MODEL = "qwen3.5:9b-q4_K_M"
PROMPT_ID = "minecraft-blueprint-v2-planner-v1"
ALLOWED_REASONS = {
    "missing_dimensions",
    "unsupported_porch",
    "conflicting_dimensions",
    "unsupported_orientation",
    "typology_feature_conflict",
    "dimensions_out_of_range",
    "missing_material_choices",
    "unsupported_stairs",
    "unsupported_material",
    "insufficient_height_for_levels",
}

SYSTEM_PROMPT = """Jesteś planerem budowli Minecraft. Zwróć dokładnie jeden obiekt JSON, bez markdownu i bez tekstu poza JSON.
Wybierz jedną z odpowiedzi:
1) Generacja: {"decision":"generate","blueprint":{...}}
2) Dopytanie: {"decision":"clarify","reason_codes":[...],"questions":[...]}.

Blueprint musi mieć schema_version=2, name (krótki identyfikator snake_case), type (cabin lub pavilion), size z x/y/z oraz materials. Opcjonalne pola: roof_shape (flat lub gable; domyślnie flat), levels (1–4; domyślnie 1; tylko cabin), room_dividers (lista unikalnych x; domyślnie []; tylko cabin). Nie dodawaj innych pól.
Wymiary: x,z od 5 do 32; y od 4 do 24; objętość najwyżej 16384. Dach gable wymaga y>=5. Chata ma dwublokowe drzwi na północnej ścianie i po jednym oknie po bokach. Pawilon jest otwarty i ma cztery podpory narożne.
Materiały:
- floor: minecraft:oak_planks, minecraft:spruce_planks, minecraft:birch_planks
- wall i roof: minecraft:oak_planks, minecraft:spruce_planks, minecraft:birch_planks, minecraft:stone_bricks, minecraft:cobblestone, minecraft:oak_log, minecraft:spruce_log
- support: minecraft:oak_log, minecraft:spruce_log, minecraft:stone_bricks
- door: minecraft:oak_door, minecraft:spruce_door, minecraft:birch_door
- window: minecraft:glass
Materiały dla cabin to floor, wall, roof, door, window; dla pavilion: floor, support, roof.
Jeśli brakuje wymaganych wymiarów lub wyborów materiałów, wymagania są sprzeczne, wykraczają poza limity albo proszą o nieobsługiwaną twardą cechę, wybierz clarify i zadaj krótkie pytanie. Nie zgaduj i nie pomijaj twardych wymagań.
Dozwolone reason_codes: missing_dimensions, unsupported_porch, conflicting_dimensions, unsupported_orientation, typology_feature_conflict, dimensions_out_of_range, missing_material_choices, unsupported_stairs, unsupported_material, insufficient_height_for_levels."""


def _read_cases(split: str) -> list[dict[str, Any]]:
    filenames = ["development.json", "holdout.json"] if split == "all" else [f"{split}.json"]
    cases: list[dict[str, Any]] = []
    for filename in filenames:
        path = PROMPT_DIR / filename
        data = json.loads(path.read_text(encoding="utf-8"))
        cases.extend({**case, "benchmark_split": data["split"]} for case in data["cases"])
    return cases


def _request_case(base_url: str, model: str, case: dict[str, Any]) -> dict[str, Any]:
    user_content = (
        f"Prośba użytkownika:\n{case['prompt']}\n\n"
        f"Jawne opcje wejściowe (JSON):\n{json.dumps(case['options'], ensure_ascii=False, sort_keys=True)}"
    )
    request_body = {
        "model": model,
        "messages": [
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": user_content},
        ],
        "format": "json",
        "stream": False,
        "think": False,
        "keep_alive": "30m",
        "options": {
            "temperature": 0,
            "top_k": 20,
            "top_p": 0.95,
            "presence_penalty": 1.5,
            "seed": 42,
            "num_ctx": 8192,
            "num_predict": 800,
        },
    }
    request = urllib.request.Request(
        f"{base_url.rstrip('/')}/api/chat",
        data=json.dumps(request_body, ensure_ascii=False).encode("utf-8"),
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    started = time.perf_counter()
    with urllib.request.urlopen(request, timeout=1800) as response:
        api_response = json.loads(response.read().decode("utf-8"))
    api_response["client_elapsed_seconds"] = round(time.perf_counter() - started, 3)
    return api_response


def _validate_blueprint(raw: Any, case_id: str) -> tuple[bool, str | None, dict[str, Any] | None]:
    if not isinstance(raw, dict):
        return False, "blueprint is not a JSON object", None
    blueprint = raw
    with tempfile.TemporaryDirectory(prefix="mc-builder-model-output-") as temp_dir:
        path = Path(temp_dir) / "blueprint.json"
        path.write_text(json.dumps(blueprint, ensure_ascii=False), encoding="utf-8")
        try:
            plan = load_blueprint(path)
        except ValueError as exc:
            return False, str(exc), None
    normalized = {
        "schema_version": 2,
        "type": plan.building_type,
        "size": {"x": plan.size_x, "y": plan.size_y, "z": plan.size_z},
        "roof_shape": plan.roof_shape,
        "levels": plan.levels,
        "room_dividers": list(plan.room_dividers),
    }
    normalized["materials"] = {
        key: getattr(plan, key)
        for key in ("floor", "wall", "support", "roof", "door", "window")
        if getattr(plan, key) is not None
    }
    normalized["name"] = plan.name
    return True, None, normalized


def _score_case(case: dict[str, Any], api_response: dict[str, Any]) -> dict[str, Any]:
    content = api_response.get("message", {}).get("content", "")
    result: dict[str, Any] = {
        "id": case["id"],
        "family": case["family"],
        "split": case["benchmark_split"],
        "expected_decision": case["expected_decision"],
        "expected_blueprint": case.get("expected_blueprint"),
        "expected_clarification_reasons": case.get("clarification_reasons"),
        "soft_targets": case.get("soft_targets", []),
        "raw_content": content,
        "raw_api_response": api_response,
        "json_valid": False,
        "decision_correct": False,
        "blueprint_valid": False,
        "hard_match": False,
        "clarification_reason_exact": False,
        "clarification_reason_coverage": False,
        "unexpected_clarification_reasons": [],
        "unknown_clarification_reasons": [],
        "hard_case_pass": False,
    }
    try:
        output = json.loads(content)
    except (TypeError, json.JSONDecodeError) as exc:
        result["parse_error"] = str(exc)
        return result
    result["json_valid"] = True
    result["output"] = output
    if not isinstance(output, dict):
        result["parse_error"] = "response root is not an object"
        return result

    actual_decision = output.get("decision")
    result["actual_decision"] = actual_decision
    result["decision_correct"] = actual_decision == case["expected_decision"]

    if actual_decision == "generate":
        if set(output) != {"decision", "blueprint"}:
            result["envelope_error"] = "generate response must contain only decision and blueprint"
            return result
        valid, error, normalized = _validate_blueprint(output.get("blueprint"), case["id"])
        result["blueprint_valid"] = valid
        result["blueprint_validation_error"] = error
        result["normalized_blueprint"] = normalized
        expected = case.get("expected_blueprint")
        if valid and isinstance(expected, dict):
            hard_keys = ("type", "size", "materials", "roof_shape", "levels", "room_dividers")
            defaults = {"roof_shape": "flat", "levels": 1, "room_dividers": []}
            result["hard_match"] = all(
                normalized[key] == expected.get(key, defaults.get(key))
                for key in hard_keys
            )
        result["hard_case_pass"] = bool(
            case["expected_decision"] == "generate"
            and result["decision_correct"]
            and result["blueprint_valid"]
            and result["hard_match"]
        )
    elif actual_decision == "clarify":
        if set(output) != {"decision", "reason_codes", "questions"}:
            result["envelope_error"] = "clarify response must contain decision, reason_codes, and questions"
            return result
        actual_reasons = output.get("reason_codes")
        questions = output.get("questions")
        result["actual_clarification_reasons"] = actual_reasons
        if isinstance(actual_reasons, list) and all(isinstance(reason, str) for reason in actual_reasons):
            expected_reasons = set(case.get("clarification_reasons", []))
            actual_reason_set = set(actual_reasons)
            result["clarification_reason_coverage"] = expected_reasons <= actual_reason_set
            result["clarification_reason_exact"] = expected_reasons == actual_reason_set
            result["unexpected_clarification_reasons"] = sorted(actual_reason_set - expected_reasons)
            result["unknown_clarification_reasons"] = sorted(actual_reason_set - ALLOWED_REASONS)
        result["questions_present"] = isinstance(questions, list) and bool(questions) and all(
            isinstance(question, str) and question.strip() for question in questions
        )
        result["hard_case_pass"] = bool(
            case["expected_decision"] == "clarify"
            and result["decision_correct"]
            and result["clarification_reason_coverage"]
            and not result["unknown_clarification_reasons"]
            and result["questions_present"]
        )
    return result


def _summary(records: list[dict[str, Any]], model: str, base_url: str) -> dict[str, Any]:
    total = len(records)
    expected_generate = [record for record in records if record["expected_decision"] == "generate"]
    expected_clarify = [record for record in records if record["expected_decision"] == "clarify"]
    return {
        "created_at_utc": datetime.now(timezone.utc).isoformat(),
        "benchmark_version": 1,
        "contract_version": 2,
        "response_contract_version": 1,
        "prompt_id": PROMPT_ID,
        "model": model,
        "model_digest": _RUN_METADATA.get("model_digest"),
        "ollama_version": _RUN_METADATA.get("ollama_version"),
        "model_capabilities": _RUN_METADATA.get("model_capabilities", []),
        "model_show_details": _RUN_METADATA.get("model_show_details", {}),
        "base_url": base_url,
        "inference_settings": {
            "format": "json",
            "think": False,
            "keep_alive": "30m",
            "temperature": 0,
            "top_k": 20,
            "top_p": 0.95,
            "presence_penalty": 1.5,
            "seed": 42,
            "num_ctx": 8192,
            "num_predict": 800,
        },
        "cases": total,
        "json_valid": sum(record["json_valid"] for record in records),
        "decision_correct": sum(record["decision_correct"] for record in records),
        "generation_cases": len(expected_generate),
        "valid_blueprints": sum(record["blueprint_valid"] for record in expected_generate),
        "hard_match": sum(record["hard_match"] for record in expected_generate),
        "clarification_cases": len(expected_clarify),
        "clarification_reason_exact": sum(record["clarification_reason_exact"] for record in expected_clarify),
        "clarification_reason_coverage": sum(record["clarification_reason_coverage"] for record in expected_clarify),
        "unexpected_clarification_reasons": sum(len(record.get("unexpected_clarification_reasons", [])) for record in expected_clarify),
        "unknown_clarification_reasons": sum(len(record.get("unknown_clarification_reasons", [])) for record in expected_clarify),
        "hard_case_pass": sum(record["hard_case_pass"] for record in records),
        "total_duration_seconds": round(sum(record.get("raw_api_response", {}).get("total_duration", 0) for record in records) / 1e9, 3),
        "total_output_tokens": sum(record.get("raw_api_response", {}).get("eval_count", 0) for record in records),
        "soft_targets_for_human_review": [
            {"id": record["id"], "targets": record["soft_targets"], "output": record.get("raw_content", "")}
            for record in records if record.get("soft_targets")
        ],
    }


_RUN_METADATA: dict[str, Any] = {}


def _get_json(url: str, payload: dict[str, Any] | None = None) -> dict[str, Any]:
    data = None if payload is None else json.dumps(payload).encode("utf-8")
    request = urllib.request.Request(
        url,
        data=data,
        headers={"Content-Type": "application/json"} if data is not None else {},
        method="GET" if data is None else "POST",
    )
    with urllib.request.urlopen(request, timeout=30) as response:
        return json.loads(response.read().decode("utf-8"))


def main() -> int:
    parser = argparse.ArgumentParser(description="Evaluate a local Ollama model on the fixed prompt benchmark.")
    parser.add_argument("--model", default=DEFAULT_MODEL, help=f"Ollama model tag (default: {DEFAULT_MODEL})")
    parser.add_argument("--model-digest", default="", help="Digest copied from 'ollama ls' for reproducibility")
    parser.add_argument("--base-url", default="http://localhost:11434", help="Ollama API base URL")
    parser.add_argument("--split", choices=("development", "holdout", "all"), default="all")
    parser.add_argument("--output-dir", type=Path, default=ROOT / "build" / "baseline-qwen35-9b-q4-k-m")
    args = parser.parse_args()

    try:
        cases = _read_cases(args.split)
        _RUN_METADATA["ollama_version"] = _get_json(f"{args.base_url.rstrip('/')}/api/version").get("version")
        show = _get_json(f"{args.base_url.rstrip('/')}/api/show", {"model": args.model})
        _RUN_METADATA["model_digest"] = args.model_digest or None
        _RUN_METADATA["model_capabilities"] = show.get("capabilities", [])
        _RUN_METADATA["model_show_details"] = show.get("details", {})
    except (OSError, json.JSONDecodeError, KeyError, TypeError) as exc:
        print(f"Could not load benchmark or contact Ollama: {exc}", file=sys.stderr)
        return 2

    args.output_dir.mkdir(parents=True, exist_ok=True)
    records: list[dict[str, Any]] = []
    raw_path = args.output_dir / f"{args.split}.jsonl"
    with raw_path.open("w", encoding="utf-8", newline="\n") as raw_file:
        for index, case in enumerate(cases, start=1):
            try:
                api_response = _request_case(args.base_url, args.model, case)
                record = _score_case(case, api_response)
            except (OSError, urllib.error.URLError, TimeoutError, json.JSONDecodeError) as exc:
                record = {
                    "id": case["id"],
                    "family": case["family"],
                    "split": case["benchmark_split"],
                    "expected_decision": case["expected_decision"],
                    "request_error": str(exc),
                    "json_valid": False,
                    "decision_correct": False,
                    "blueprint_valid": False,
                    "hard_match": False,
                    "clarification_reason_exact": False,
                    "hard_case_pass": False,
                }
            records.append(record)
            raw_file.write(json.dumps(record, ensure_ascii=False) + "\n")
            raw_file.flush()
            if record.get("request_error"):
                print(f"FAIL {index}/{len(cases)} {case['id']}: {record['request_error']}")
            else:
                print(
                    f"{index}/{len(cases)} {case['id']}: decision={record.get('actual_decision', 'invalid')} "
                    f"json={record['json_valid']} blueprint={record['blueprint_valid']} hard={record['hard_case_pass']}"
                )

    summary = _summary(records, args.model, args.base_url)
    summary_path = args.output_dir / f"{args.split}-summary.json"
    summary_path.write_text(json.dumps(summary, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"\nSummary: {summary_path}")
    split_names = sorted({record["split"] for record in records}) if args.split == "all" else []
    for split_name in split_names:
        split_records = [record for record in records if record["split"] == split_name]
        split_summary = _summary(split_records, args.model, args.base_url)
        split_path = args.output_dir / f"{split_name}-summary.json"
        split_path.write_text(json.dumps(split_summary, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print(
            f"{split_name}: hard-case pass {split_summary['hard_case_pass']}/{split_summary['cases']}; "
            f"valid blueprints {split_summary['valid_blueprints']}/{split_summary['generation_cases']}; "
            f"clarification-reason coverage {split_summary['clarification_reason_coverage']}/{split_summary['clarification_cases']}"
        )
    print(
        f"Hard-case pass: {summary['hard_case_pass']}/{summary['cases']}; "
        f"JSON: {summary['json_valid']}/{summary['cases']}; "
        f"valid generation blueprints: {summary['valid_blueprints']}/{summary['generation_cases']}; "
        f"clarification reason coverage: {summary['clarification_reason_coverage']}/{summary['clarification_cases']}"
    )
    return 0 if all(not record.get("request_error") for record in records) else 1


if __name__ == "__main__":
    raise SystemExit(main())
