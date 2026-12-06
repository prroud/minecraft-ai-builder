from __future__ import annotations

import json
import re
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Optional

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
SUPPORT_BLOCKS = {
    "minecraft:oak_log",
    "minecraft:spruce_log",
    "minecraft:stone_bricks",
}
ROOF_BLOCKS = WALL_BLOCKS
DOOR_BLOCKS = {
    "minecraft:oak_door",
    "minecraft:spruce_door",
    "minecraft:birch_door",
}
WINDOW_BLOCKS = {"minecraft:glass"}
MATERIAL_BLOCKS = {
    "floor": FLOOR_BLOCKS,
    "wall": WALL_BLOCKS,
    "support": SUPPORT_BLOCKS,
    "roof": ROOF_BLOCKS,
    "door": DOOR_BLOCKS,
    "window": WINDOW_BLOCKS,
}
ID_PATTERN = re.compile(r"^[a-z0-9_.-]+:[a-z0-9_./-]+$")
ROOT_FIELDS = {"schema_version", "name", "type", "size", "materials", "roof_shape", "levels", "room_dividers"}


@dataclass(frozen=True)
class Blueprint:
    name: str
    building_type: str
    size_x: int
    size_y: int
    size_z: int
    floor: str
    roof: str
    roof_shape: str = "flat"
    levels: int = 1
    room_dividers: tuple[int, ...] = ()
    wall: Optional[str] = None
    support: Optional[str] = None
    door: Optional[str] = None
    window: Optional[str] = None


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
    unknown_root = set(raw) - ROOT_FIELDS
    if unknown_root:
        raise ValueError(f"Unknown blueprint field(s): {', '.join(sorted(unknown_root))}")
    schema_version = raw.get("schema_version")
    if isinstance(schema_version, bool) or schema_version != 2:
        raise ValueError("Unsupported schema_version; expected 2")

    building_type = raw.get("type")
    if not isinstance(building_type, str) or building_type not in {"cabin", "pavilion"}:
        raise ValueError("'type' must be 'cabin' or 'pavilion'")
    roof_shape = raw.get("roof_shape", "flat")
    if not isinstance(roof_shape, str) or roof_shape not in {"flat", "gable"}:
        raise ValueError("'roof_shape' must be 'flat' or 'gable'")
    levels = _require_int(raw.get("levels", 1), "levels")
    if not 1 <= levels <= 4:
        raise ValueError("'levels' must be between 1 and 4")
    size = raw.get("size")
    materials = raw.get("materials")
    if not isinstance(size, dict) or not isinstance(materials, dict):
        raise ValueError("Blueprint needs 'size' and 'materials' objects")
    if set(size) != {"x", "y", "z"}:
        raise ValueError("'size' must contain exactly x, y, and z")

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
    roof_base = y - 2 if roof_shape == "gable" else y - 1
    if roof_base - 1 < levels * 2:
        raise ValueError("Height must leave at least two blocks per level below the roof")
    if roof_shape == "gable" and y < 5:
        raise ValueError("A gable roof requires a height of at least 5 blocks")
    if building_type != "cabin" and levels != 1:
        raise ValueError("'levels' greater than 1 are only supported for cabins")

    dividers_raw = raw.get("room_dividers", [])
    if not isinstance(dividers_raw, list):
        raise ValueError("'room_dividers' must be a list of x coordinates")
    dividers = tuple(_require_int(value, "room_dividers item") for value in dividers_raw)
    if building_type != "cabin" and dividers:
        raise ValueError("'room_dividers' are only supported for cabins")
    if any(value < 2 or value > x - 3 for value in dividers) or len(set(dividers)) != len(dividers):
        raise ValueError("Room divider x coordinates must be unique and leave space on both sides")

    required = ("floor", "wall", "roof", "door", "window") if building_type == "cabin" else ("floor", "roof", "support")
    unknown_materials = set(materials) - set(required)
    if unknown_materials:
        raise ValueError(f"Unsupported material role(s) for {building_type}: {', '.join(sorted(unknown_materials))}")
    missing_materials = set(required) - set(materials)
    if missing_materials:
        raise ValueError(f"Missing required material role(s): {', '.join(sorted(missing_materials))}")
    resolved: dict[str, Optional[str]] = {key: None for key in MATERIAL_BLOCKS}
    for key in required:
        block_id = materials.get(key)
        if not isinstance(block_id, str) or not ID_PATTERN.fullmatch(block_id):
            raise ValueError(f"materials.{key} must be a namespaced block ID")
        if block_id not in MATERIAL_BLOCKS[key]:
            allowed = ", ".join(sorted(MATERIAL_BLOCKS[key]))
            raise ValueError(f"Unsupported materials.{key} block ID: {block_id}; allowed: {allowed}")
        resolved[key] = block_id

    return Blueprint(name, building_type, x, y, z, **resolved, roof_shape=roof_shape, levels=levels, room_dividers=dividers)
