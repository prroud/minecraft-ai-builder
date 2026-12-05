"""Blueprint loading and validation for the first cabin prototype"""

from __future__ import annotations

import json
import re
from dataclasses import dataclass
from pathlib import Path
from typing import Any

MAX_XZ = 32
MAX_Y = 24
MAX_VOLUME = 16_384
FLOOR_BLOCKS = {
    "minecraft:oak_planks",
    "minecraft:spruce_planks",
    "minecraft:birch_planks",
}
WALL_BLOCKS = FLOOR_BLOCKS | {
    "minecraft:stone_bricks",
    "minecraft:cobblestone",
    "minecraft:oak_log",
    "minecraft:spruce_log",
}
ROOF_BLOCKS = WALL_BLOCKS
DOOR_BLOCKS = {
    "minecraft:oak_door",
    "minecraft:spruce_door",
    "minecraft:birch_door",
}
WINDOW_BLOCKS = {
    "minecraft:glass",
}
MATERIAL_BLOCKS = {
    "floor": FLOOR_BLOCKS,
    "wall": WALL_BLOCKS,
    "roof": ROOF_BLOCKS,
    "door": DOOR_BLOCKS,
    "window": WINDOW_BLOCKS,
}
ID_PATTERN = re.compile(r"^[a-z0-9_.-]+:[a-z0-9_./-]+$")


@dataclass(frozen=True)
class Blueprint:
    name: str
    size_x: int
    size_y: int
    size_z: int
    floor: str
    wall: str
    roof: str
    door: str
    window: str


def _require_int(value: Any, label: str) -> int:
    if isinstance(value, bool) or not isinstance(value, int):
        raise ValueError(f"'{label}' must be an integer")
    return value


def load_blueprint(path: Path) -> Blueprint:
    try:
        raw = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise ValueError(f"Could not read blueprint {path}: {exc}") from exc
    if not isinstance(raw, dict):
        raise ValueError("Blueprint root must be a JSON object")
    schema_version = raw.get("schema_version")
    if isinstance(schema_version, bool) or schema_version != 1:
        raise ValueError("Unsupported schema_version; expected 1")
    size = raw.get("size")
    materials = raw.get("materials")
    if not isinstance(size, dict) or not isinstance(materials, dict):
        raise ValueError("Blueprint needs 'size' and 'materials' objects")

    name = raw.get("name")
    if not isinstance(name, str) or not name.strip():
        raise ValueError("'name' must be a non-empty string")
    x = _require_int(size.get("x"), "size.x")
    y = _require_int(size.get("y"), "size.y")
    z = _require_int(size.get("z"), "size.z")
    if not 5 <= x <= MAX_XZ or not 5 <= z <= MAX_XZ:
        raise ValueError(f"Footprint dimensions must be between 5 and {MAX_XZ}")
    if not 4 <= y <= MAX_Y:
        raise ValueError(f"Height must be between 4 and {MAX_Y}")
    if x * y * z > MAX_VOLUME:
        raise ValueError(f"Structure volume exceeds the {MAX_VOLUME} block limit")

    resolved: dict[str, str] = {}
    for key in ("floor", "wall", "roof", "door", "window"):
        block_id = materials.get(key)
        if not isinstance(block_id, str) or not ID_PATTERN.fullmatch(block_id):
            raise ValueError(f"materials.{key} must be a namespaced block ID")
        if block_id not in MATERIAL_BLOCKS[key]:
            allowed = ", ".join(sorted(MATERIAL_BLOCKS[key]))
            raise ValueError(f"Unsupported materials.{key} block ID: {block_id}; allowed: {allowed}")
        resolved[key] = block_id

    return Blueprint(name, x, y, z, **resolved)
