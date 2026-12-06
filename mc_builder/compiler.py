"""Reference version of compiler.py with cabin and open pavilion geometry."""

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


def _compile_cabin(plan: Blueprint) -> list[Block]:
    blocks: list[Block] = []
    front_x = plan.size_x // 2
    side_z = plan.size_z // 2
    window_y = min(2, plan.size_y - 2)

    roof_base = plan.size_y - 2 if plan.roof_shape == "gable" else plan.size_y - 1
    divider_set = set(plan.room_dividers)
    floor_layers = {round(roof_base * level / plan.levels) for level in range(1, plan.levels)}
    for y in range(1, roof_base):
        for x in range(plan.size_x):
            if not (x == front_x and y <= 2):
                blocks.append(Block(x, y, 0, plan.wall))
            blocks.append(Block(x, y, plan.size_z - 1, plan.wall))
        for z in range(1, plan.size_z - 1):
            if not (z == side_z and y == window_y):
                blocks.append(Block(0, y, z, plan.wall))
                blocks.append(Block(plan.size_x - 1, y, z, plan.wall))
        if y in floor_layers:
            blocks.extend(Block(x, y, z, plan.floor) for x in range(1, plan.size_x - 1) for z in range(1, plan.size_z - 1))
    for x in divider_set:
        for y in range(1, roof_base):
            if y in floor_layers:
                continue
            for z in range(1, plan.size_z - 1):
                blocks.append(Block(x, y, z, plan.wall))

    blocks.extend((
        Block(0, window_y, side_z, plan.window),
        Block(plan.size_x - 1, window_y, side_z, plan.window),
    ))
    door_props = (("facing", "north"), ("half", "lower"), ("hinge", "left"), ("open", "false"), ("powered", "false"))
    blocks.append(Block(front_x, 1, 0, plan.door, door_props))
    blocks.append(Block(front_x, 2, 0, plan.door, (
        ("facing", "north"), ("half", "upper"), ("hinge", "left"), ("open", "false"), ("powered", "false"),
    )))
    return blocks


def _compile_pavilion(plan: Blueprint) -> list[Block]:
    blocks: list[Block] = []
    roof_y = plan.size_y - 1

    # Four corner posts leave all sides open.
    for x in (0, plan.size_x - 1):
        for z in (0, plan.size_z - 1):
            support_top = roof_y - 1 if plan.roof_shape == "gable" else roof_y
            for y in range(1, support_top):
                blocks.append(Block(x, y, z, plan.support))

    return blocks


def compile_blueprint(plan: Blueprint) -> list[Block]:
    blocks = [
        Block(x, 0, z, plan.floor)
        for x in range(plan.size_x)
        for z in range(plan.size_z)
    ]

    if plan.building_type == "cabin":
        blocks.extend(_compile_cabin(plan))
    elif plan.building_type == "pavilion":
        blocks.extend(_compile_pavilion(plan))
    else:
        raise ValueError(f"Unsupported building type: {plan.building_type}")

    roof_y = plan.size_y - 1
    if plan.roof_shape == "flat":
        for x in range(plan.size_x):
            for z in range(plan.size_z):
                blocks.append(Block(x, roof_y, z, plan.roof))
    else:
        center = (plan.size_x - 1) / 2
        for x in range(plan.size_x):
            y = roof_y - round(abs(x - center) * 2 / (plan.size_x - 1))
            for z in range(plan.size_z):
                blocks.append(Block(x, y, z, plan.roof))

    return sorted(blocks)
