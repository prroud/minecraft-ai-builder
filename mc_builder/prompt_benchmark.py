"""Check the prompt benchmark corpus and its schema-v2 gold blueprints."""

from __future__ import annotations

import json
import sys
import tempfile
from pathlib import Path
from typing import Any

from .blueprint import load_blueprint


ROOT = Path(__file__).resolve().parent.parent
CORPUS_DIR = ROOT / "benchmarks" / "prompts"
RESPONSE_SCHEMA = ROOT / "schemas" / "planner-response-v1.schema.json"
SPLITS = ("development", "holdout")


class CorpusFailure(Exception):
    pass


def _require(condition: bool, message: str) -> None:
    if not condition:
        raise CorpusFailure(message)


def _read_split(split: str) -> list[dict[str, Any]]:
    path = CORPUS_DIR / f"{split}.json"
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise CorpusFailure(f"Could not read {path}: {exc}") from exc
    _require(data.get("benchmark_version") == 1, f"{split}: unsupported benchmark_version")
    _require(data.get("contract_version") == 2, f"{split}: expected schema-v2 targets")
    _require(data.get("split") == split, f"{split}: split label does not match file")
    cases = data.get("cases")
    _require(isinstance(cases, list) and bool(cases), f"{split}: cases must be a non-empty list")
    return cases


def _read_clarification_codes() -> set[str]:
    try:
        schema = json.loads(RESPONSE_SCHEMA.read_text(encoding="utf-8"))
        codes = schema["oneOf"][1]["properties"]["reason_codes"]["items"]["enum"]
    except (OSError, json.JSONDecodeError, KeyError, IndexError, TypeError) as exc:
        raise CorpusFailure(f"Could not read clarification codes from {RESPONSE_SCHEMA}: {exc}") from exc
    _require(isinstance(codes, list) and all(isinstance(code, str) for code in codes), "invalid clarification reason-code enum")
    return set(codes)


def _check_case(case: dict[str, Any], split: str, seen_ids: set[str], seen_families: set[str], reason_codes: set[str]) -> None:
    case_id = case.get("id")
    family = case.get("family")
    _require(isinstance(case_id, str) and case_id, f"{split}: every case needs an id")
    _require(case_id not in seen_ids, f"duplicate case id: {case_id}")
    _require(isinstance(family, str) and family, f"{case_id}: every case needs a family")
    _require(family not in seen_families, f"prompt family appears across splits: {family}")
    _require(isinstance(case.get("prompt"), str) and case["prompt"].strip(), f"{case_id}: empty prompt")
    _require(case.get("language") == "pl", f"{case_id}: expected language tag 'pl'")
    _require(isinstance(case.get("options"), dict), f"{case_id}: options must be an object")

    decision = case.get("expected_decision")
    if decision == "generate":
        expected = case.get("expected_blueprint")
        _require(isinstance(expected, dict), f"{case_id}: generation case needs expected_blueprint")
        blueprint = {"schema_version": 2, "name": case_id, **expected}
        with tempfile.TemporaryDirectory(prefix="mc-builder-prompt-case-") as temp_dir:
            path = Path(temp_dir) / "blueprint.json"
            path.write_text(json.dumps(blueprint, ensure_ascii=False), encoding="utf-8")
            try:
                load_blueprint(path)
            except ValueError as exc:
                raise CorpusFailure(f"{case_id}: invalid expected blueprint: {exc}") from exc
        _require("clarification_reasons" not in case, f"{case_id}: generation case has clarification labels")
    elif decision == "clarify":
        reasons = case.get("clarification_reasons")
        _require(isinstance(reasons, list) and bool(reasons), f"{case_id}: clarification case needs reason labels")
        unknown_reasons = set(reasons) - reason_codes
        _require(not unknown_reasons, f"{case_id}: unknown clarification reason(s): {', '.join(sorted(unknown_reasons))}")
        _require("expected_blueprint" not in case, f"{case_id}: clarification case must not have a target blueprint")
    else:
        raise CorpusFailure(f"{case_id}: expected_decision must be 'generate' or 'clarify'")

    seen_ids.add(case_id)
    seen_families.add(family)


def main() -> int:
    seen_ids: set[str] = set()
    seen_families: set[str] = set()
    totals: dict[str, tuple[int, int]] = {}
    try:
        reason_codes = _read_clarification_codes()
        for split in SPLITS:
            cases = _read_split(split)
            for case in cases:
                _check_case(case, split, seen_ids, seen_families, reason_codes)
            generated = sum(case["expected_decision"] == "generate" for case in cases)
            clarified = len(cases) - generated
            totals[split] = (generated, clarified)
            print(f"PASS {split}: {len(cases)} cases ({generated} generate, {clarified} clarify)")
    except CorpusFailure as exc:
        print(f"FAIL prompt benchmark corpus: {exc}", file=sys.stderr)
        return 1

    total_cases = sum(sum(counts) for counts in totals.values())
    print(f"Prompt benchmark corpus: {total_cases} cases, unique IDs and disjoint families; gold blueprints pass schema-v2 validation")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
