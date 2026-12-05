"""Compile a cabin blueprint into deterministic block placements."""

from __future__ import annotations
from dataclasses import dataclass
from .blueprint import Blueprint


@dataclass(frozen=True, order=True)
class Block:
    x: int
    y: int
    z: int
    name: str
    properties: tuple[tuple[str, str], ...] = ()


def compile_blueprint(plan: Blueprint) -> list[Block]:
    blocks: list[Block] = []

    # One solid floot layer
    for x in range(plan.size_x):
        for z in range(plan.size_z):
            blocks.append(Block(x, 0, z, plan.floor))

    front_x = plan.size_x // 2
    side_z = plan.size_z // 2
    window_y = min(2, plan.size_y - 2)

    # Perimeter walls, leaving a two-block front door and one window on each side
    for y in range(1, plan.size_y - 1):
        for x in range(plan.size_x):
            if not (x == front_x and y <= 2):
                blocks.append(Block(x, y, 0, plan.wall))
            blocks.append(Block(x, y, plan.size_z - 1, plan.wall))

        for z in range(1, plan.size_z - 1):
            if not (z == side_z and y == window_y):
                blocks.append(Block(0, y, z, plan.wall))
                blocks.append(Block(plan.size_x - 1, y, z, plan.wall))

    # Glass blocks are used instead of panes to avoid connection-state ambiguity.
    blocks.append(Block(0, window_y, side_z, plan.window))
    blocks.append(Block(plan.size_x - 1, window_y, side_z, plan.window))

    door_props = (("facing", "north"), ("half", "lower"), ("hinge", "left"), ("open", "false"), ("powered", "false"))
    blocks.append(Block(front_x, 1, 0, plan.door, door_props))
    blocks.append(Block(front_x, 2, 0, plan.door, (("facing", "north"), ("half", "upper"), ("hinge", "left"), ("open", "false"), ("powered", "false"))))

    # A flat, full-block roof caps the structure.
    roof_y = plan.size_y - 1
    for x in range(plan.size_x):
        for z in range(plan.size_z):
            blocks.append(Block(x, roof_y, z, plan.roof))

    return sorted(blocks)
