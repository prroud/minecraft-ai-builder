"""Validate the separated Qwen LoRA pilot data and its fresh holdout."""

from __future__ import annotations

import json
import re
import sys
import tempfile
from pathlib import Path
from typing import Any

from .blueprint import load_blueprint


ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT / "datasets" / "qwen35-blueprint-v2-pilot"
HOLDOUT_FILE = ROOT / "benchmarks" / "prompts" / "holdout-lora-v1.json"
RESPONSE_SCHEMA = ROOT / "schemas" / "planner-response-v1.schema.json"
OLD_BENCHMARKS = (
    ROOT / "benchmarks" / "prompts" / "development.json",
    ROOT / "benchmarks" / "prompts" / "holdout.json",
)


class DataFailure(Exception):
    pass


def _require(condition: bool, message: str) -> None:
    if not condition:
        raise DataFailure(message)


def _read_json(path: Path) -> Any:
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise DataFailure(f"Could not read {path}: {exc}") from exc


def _normal_prompt(prompt: str) -> str:
    return re.sub(r"\s+", " ", prompt.casefold()).strip()


def _validate_blueprint(raw: Any, case_id: str) -> None:
    _require(isinstance(raw, dict), f"{case_id}: expected blueprint must be an object")
    complete = {"schema_version": 2, "name": case_id, **raw}
    with tempfile.TemporaryDirectory(prefix="mc-builder-pilot-data-") as temp_dir:
        path = Path(temp_dir) / "blueprint.json"
        path.write_text(json.dumps(complete, ensure_ascii=False), encoding="utf-8")
        try:
            load_blueprint(path)
        except ValueError as exc:
            raise DataFailure(f"{case_id}: invalid schema-v2 blueprint: {exc}") from exc


def _validate_response(response: Any, case_id: str, reason_codes: set[str]) -> str:
    _require(isinstance(response, dict), f"{case_id}: target_response must be an object")
    decision = response.get("decision")
    if decision == "generate":
        _require(set(response) == {"decision", "blueprint"}, f"{case_id}: malformed generate response")
        _validate_blueprint(response.get("blueprint"), case_id)
    elif decision == "clarify":
        _require(set(response) == {"decision", "reason_codes", "questions"}, f"{case_id}: malformed clarify response")
        labels = response.get("reason_codes")
        questions = response.get("questions")
        _require(isinstance(labels, list) and bool(labels), f"{case_id}: clarification needs reason codes")
        _require(all(isinstance(label, str) and label in reason_codes for label in labels), f"{case_id}: unknown reason code")
        _require(len(set(labels)) == len(labels), f"{case_id}: duplicate reason codes")
        _require(isinstance(questions, list) and bool(questions), f"{case_id}: clarification needs questions")
        _require(all(isinstance(question, str) and question.strip() for question in questions), f"{case_id}: empty clarification question")
    else:
        raise DataFailure(f"{case_id}: decision must be generate or clarify")
    return decision


def _dimension_axes_are_explicit(prompt: str, options: dict[str, Any], case_id: str) -> None:
    if "size" in options:
        return
    normalized = prompt.casefold()
    width = any(word in normalized for word in ("szerokość", "szerokości", "szeroka", "szeroką", "szeroki"))
    height = any(word in normalized for word in ("wysokość", "wysokości", "wysoka", "wysoką", "wysoki"))
    depth = any(word in normalized for word in ("głębokość", "głębokości", "głęboka", "głęboką", "głęboki"))
    _require(width and height and depth, f"{case_id}: generation prompt must label width, height, and depth")


def main() -> int:
    try:
        manifest = _read_json(DATA_DIR / "manifest.json")
        holdout = _read_json(HOLDOUT_FILE)
        schema = _read_json(RESPONSE_SCHEMA)
        train_path = DATA_DIR / manifest["train_file"]
        train_cases = [json.loads(line) for line in train_path.read_text(encoding="utf-8").splitlines() if line.strip()]
        reason_codes = set(schema["oneOf"][1]["properties"]["reason_codes"]["items"]["enum"])

        _require(manifest.get("blueprint_contract_version") == 2, "manifest must target blueprint v2")
        _require(manifest.get("response_contract_version") == 1, "manifest must target response v1")
        _require(len(train_cases) == manifest.get("train_examples"), "manifest training count does not match train.jsonl")
        _require(holdout.get("split") == "holdout-lora-v1", "holdout file has the wrong split label")
        _require(holdout.get("contract_version") == 2, "holdout must target blueprint v2")
        _require(holdout.get("response_contract_version") == 1, "holdout must target response v1")
        holdout_cases = holdout.get("cases")
        _require(isinstance(holdout_cases, list) and bool(holdout_cases), "holdout needs cases")

        ids: set[str] = set()
        train_families: set[str] = set()
        train_prompts: set[str] = set()
        train_decisions = {"generate": 0, "clarify": 0}
        for case in train_cases:
            case_id = case.get("id")
            family = case.get("family")
            prompt = case.get("prompt")
            options = case.get("options")
            _require(isinstance(case_id, str) and case_id and case_id not in ids, "training IDs must be unique")
            _require(isinstance(family, str) and family and family not in train_families, f"{case_id}: duplicate training family")
            _require(case.get("source") == "project-authored", f"{case_id}: non-project source needs rights metadata")
            _require(case.get("language") == "pl", f"{case_id}: language must be pl")
            _require(isinstance(prompt, str) and prompt.strip(), f"{case_id}: prompt is empty")
            _require(isinstance(options, dict), f"{case_id}: options must be an object")
            decision = _validate_response(case.get("target_response"), case_id, reason_codes)
            if decision == "generate":
                _dimension_axes_are_explicit(prompt, options, case_id)
            ids.add(case_id)
            train_families.add(family)
            train_prompts.add(_normal_prompt(prompt))
            train_decisions[decision] += 1

        holdout_families: set[str] = set()
        holdout_prompts: set[str] = set()
        holdout_decisions = {"generate": 0, "clarify": 0}
        for case in holdout_cases:
            case_id = case.get("id")
            family = case.get("family")
            prompt = case.get("prompt")
            options = case.get("options")
            _require(isinstance(case_id, str) and case_id and case_id not in ids, "case IDs must be unique across train and holdout")
            _require(isinstance(family, str) and family and family not in holdout_families, f"{case_id}: duplicate holdout family")
            _require(family not in train_families, f"{case_id}: prompt family overlaps training")
            _require(isinstance(prompt, str) and prompt.strip(), f"{case_id}: prompt is empty")
            _require(isinstance(options, dict), f"{case_id}: options must be an object")
            _require(_normal_prompt(prompt) not in train_prompts, f"{case_id}: exact normalized prompt overlaps training")
            decision = case.get("expected_decision")
            if decision == "generate":
                _dimension_axes_are_explicit(prompt, options, case_id)
                _validate_blueprint(case.get("expected_blueprint"), case_id)
            elif decision == "clarify":
                labels = case.get("clarification_reasons")
                _require(isinstance(labels, list) and bool(labels), f"{case_id}: clarification needs reason labels")
                _require(all(isinstance(label, str) and label in reason_codes for label in labels), f"{case_id}: unknown clarification reason")
                _require("expected_blueprint" not in case, f"{case_id}: clarification must not have a blueprint target")
            else:
                raise DataFailure(f"{case_id}: expected_decision must be generate or clarify")
            ids.add(case_id)
            holdout_families.add(family)
            holdout_prompts.add(_normal_prompt(prompt))
            holdout_decisions[decision] += 1

        _require(not (train_prompts & holdout_prompts), "exact prompt overlap between train and holdout")
        old_prompts: set[str] = set()
        for path in OLD_BENCHMARKS:
            old_data = _read_json(path)
            old_prompts.update(_normal_prompt(case["prompt"]) for case in old_data["cases"])
        _require(not (train_prompts & old_prompts), "training includes an old benchmark prompt")
        _require(not (holdout_prompts & old_prompts), "fresh holdout reuses a prompt from an old benchmark")
        _require(train_decisions == manifest.get("task_mix"), "manifest task mix does not match training labels")
    except (DataFailure, OSError, json.JSONDecodeError, KeyError, TypeError) as exc:
        print(f"FAIL pilot dataset: {exc}", file=sys.stderr)
        return 1

    print(f"PASS training: {len(train_cases)} original examples ({train_decisions['generate']} generate, {train_decisions['clarify']} clarify)")
    print(f"PASS fresh holdout: {len(holdout_cases)} cases ({holdout_decisions['generate']} generate, {holdout_decisions['clarify']} clarify)")
    print("PASS: train and holdout have disjoint IDs, prompt families, and exact prompts; neither reuses old benchmark prompts")
    print("PASS: all generated targets pass the schema-v2 semantic validator; clarification reason codes are recognized")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
