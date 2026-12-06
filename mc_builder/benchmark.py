"""Run fixed geometry checks for the supported building types."""

from __future__ import annotations

import json
import sys
from pathlib import Path
from typing import Any

from .blueprint import Blueprint, load_blueprint
from .compiler import Block, compile_blueprint


ROOT = Path(__file__).resolve().parent.parent
CASE_FILE = ROOT / "benchmarks" / "cases.json"
INVALID_CASES = [
    ("too-many-levels", "levels' must be between 1 and 4"),
    ("unsupported-roof", "'roof_shape' must be 'flat' or 'gable'"),
    ("duplicate-room-divider", "Room divider x coordinates must be unique"),
    ("schema-v1", "Unsupported schema_version; expected 2"),
    ("unknown-blueprint-field", "Unknown blueprint field(s): style"),
]


class BenchmarkFailure(Exception):
    pass


def _require(condition: bool, message: str) -> None:
    if not condition:
        raise BenchmarkFailure(message)


def _check_case(case: dict[str, Any]) -> tuple[int, list[str]]:
    blueprint_path = (CASE_FILE.parent / case["blueprint"]).resolve()
    plan = load_blueprint(blueprint_path)
    blocks = compile_blueprint(plan)
    checks = ["blueprint-valid"]

    _require(plan.building_type == case["type"], f"expected type {case['type']}, got {plan.building_type}")
    _require([plan.size_x, plan.size_y, plan.size_z] == case["size"], "dimensions differ from the benchmark case")
    checks.append("type-and-size")

    _require(blocks == compile_blueprint(plan), "same blueprint produced different placements")
    checks.append("deterministic")

    positions = {(block.x, block.y, block.z) for block in blocks}
    _require(len(positions) == len(blocks), "multiple blocks occupy the same position")
    for block in blocks:
        _require(0 <= block.x < plan.size_x, f"x coordinate outside bounds: {block.x}")
        _require(0 <= block.y < plan.size_y, f"y coordinate outside bounds: {block.y}")
        _require(0 <= block.z < plan.size_z, f"z coordinate outside bounds: {block.z}")
    checks.append("unique-and-in-bounds")

    floor_y = {(block.x, block.z) for block in blocks if block.y == 0 and block.name == plan.floor}
    expected_floor = {(x, z) for x in range(plan.size_x) for z in range(plan.size_z)}
    _require(floor_y == expected_floor, "floor is incomplete or contains unexpected positions")

    roof_y = plan.size_y - 1
    roof_blocks = [block for block in blocks if block.name == plan.roof]
    if plan.roof_shape == "flat":
        roof = {(block.x, block.z) for block in roof_blocks if block.y == roof_y}
        _require(roof == expected_floor, "roof is incomplete or contains unexpected positions")
    else:
        for x in range(plan.size_x):
            expected_y = roof_y - round(abs(x - (plan.size_x - 1) / 2) * 2 / (plan.size_x - 1))
            row = {(block.z, block.y) for block in roof_blocks if block.x == x}
            _require(row == {(z, expected_y) for z in range(plan.size_z)}, f"gable roof row {x} is incomplete or misplaced")
    checks.append("complete-floor-and-roof")

    if plan.building_type == "cabin":
        front_x = plan.size_x // 2
        side_z = plan.size_z // 2
        window_y = min(2, plan.size_y - 2)
        doors = [block for block in blocks if block.name == plan.door]
        door_parts = {(block.x, block.y, block.z, dict(block.properties).get("half")) for block in doors}
        expected_doors = {(front_x, 1, 0, "lower"), (front_x, 2, 0, "upper")}
        _require(door_parts == expected_doors, "front door must have lower and upper halves")
        windows = {(block.x, block.y, block.z) for block in blocks if block.name == plan.window}
        expected_windows = {(0, window_y, side_z), (plan.size_x - 1, window_y, side_z)}
        _require(windows == expected_windows, "side windows are missing or misplaced")
        _require((front_x, 1, plan.size_z - 1) in positions, "back wall has an unexpected door opening")
        if plan.levels > 1:
            roof_base = plan.size_y - 2 if plan.roof_shape == "gable" else plan.size_y - 1
            for level in range(1, plan.levels):
                floor_y = round(roof_base * level / plan.levels)
                expected_inner_floor = {(x, z) for x in range(1, plan.size_x - 1) for z in range(1, plan.size_z - 1)}
                actual_floor = {(block.x, block.z) for block in blocks if block.y == floor_y and block.name == plan.floor and (block.x, block.z) in expected_inner_floor}
                _require(actual_floor == expected_inner_floor, f"interior floor missing at level boundary y={floor_y}")
            checks.append("multi-level-interior-floors")
        for divider_x in plan.room_dividers:
            divider = {(block.y, block.z) for block in blocks if block.x == divider_x and block.name == plan.wall}
            expected_divider_blocks = (roof_base - 1 - len({round(roof_base * level / plan.levels) for level in range(1, plan.levels)})) * (plan.size_z - 2)
            _require(len(divider) >= expected_divider_blocks, f"room divider at x={divider_x} is incomplete")
        if plan.room_dividers:
            checks.append("room-dividers")
        checks.append("door-windows-and-enclosed-walls")
    elif plan.building_type == "pavilion":
        roof_y = plan.size_y - 1
        supports = {
            (block.x, block.y, block.z)
            for block in blocks
            if block.name == plan.support and 1 <= block.y < roof_y
        }
        expected_supports = {
            (x, y, z)
            for x in (0, plan.size_x - 1)
            for z in (0, plan.size_z - 1)
            for y in range(1, roof_y)
        }
        _require(supports == expected_supports, "pavilion must have four full-height corner supports")
        middle_layers = {(block.x, block.y, block.z) for block in blocks if 1 <= block.y < roof_y}
        _require(middle_layers == expected_supports, "pavilion sides must remain open")
        checks.append("four-supports-and-open-sides")
    else:
        raise BenchmarkFailure(f"unsupported building type in benchmark: {plan.building_type}")

    _require(len(blocks) == case["blocks"], f"expected {case['blocks']} blocks, got {len(blocks)}")
    checks.append("expected-block-count")
    return len(blocks), checks


def _check_invalid_cases() -> tuple[int, int]:
    passed = 0
    for case_id, expected in INVALID_CASES:
        path = ROOT / "examples" / "invalid" / f"{case_id}.json"
        try:
            load_blueprint(path)
        except ValueError as exc:
            _require(expected in str(exc), f"expected rejection containing {expected!r}, got: {exc}")
            print(f"PASS invalid-{case_id}: rejected ({expected})")
            passed += 1
        else:
            print(f"FAIL invalid-{case_id}: blueprint was accepted")
    return passed, len(INVALID_CASES)


def main() -> int:
    try:
        cases = json.loads(CASE_FILE.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        print(f"Could not read benchmark cases: {exc}", file=sys.stderr)
        return 2

    failures = 0
    for case in cases:
        case_id = case.get("id", "unnamed")
        try:
            block_count, checks = _check_case(case)
            size = "x".join(str(value) for value in case["size"])
            print(f"PASS {case_id}: {case['type']} {size}, {block_count} blocks ({', '.join(checks)})")
        except (BenchmarkFailure, KeyError, TypeError, ValueError, OSError) as exc:
            failures += 1
            print(f"FAIL {case_id}: {exc}")

    passed = len(cases) - failures
    try:
        invalid_passed, invalid_total = _check_invalid_cases()
    except BenchmarkFailure as exc:
        print(f"FAIL invalid-case checks: {exc}")
        invalid_passed, invalid_total = 0, len(INVALID_CASES)
    total_passed = passed + invalid_passed
    total = len(cases) + invalid_total
    print(f"\nBenchmark: {total_passed}/{total} cases passed ({passed}/{len(cases)} valid, {invalid_passed}/{invalid_total} invalid)")
    return 0 if total_passed == total else 1


if __name__ == "__main__":
    raise SystemExit(main())
