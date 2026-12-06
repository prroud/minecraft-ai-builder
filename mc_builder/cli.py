"""Command-line interface for generating a structure NBT file."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from .blueprint import load_blueprint
from .compiler import compile_blueprint
from .nbt import write_structure

def main() -> int:
    parser = argparse.ArgumentParser(description="Compile a Minecraft building blueprint to Java structure NBT.")
    parser.add_argument("blueprint", type=Path, help="Path to schema-version 2 JSON blueprint")
    parser.add_argument("--output", type=Path, default=Path("build/pavilion.nbt"), help="Output .nbt path")
    args = parser.parse_args()

    try:
        plan = load_blueprint(args.blueprint)
        blocks = compile_blueprint(plan)
        write_structure(args.output, (plan.size_x, plan.size_y, plan.size_z), blocks)
    except ValueError as exc:
        print(f'Error: {exc}', file=sys.stderr)
        return 2
    except OSError as exc:
        print(f"Error writing output: {exc}", file=sys.stderr)
        return 1

    print(f'Wrote {args.output} ({len(blocks)} blocks, {plan.size_x}x{plan.size_y}x{plan.size_z})')
    return 0
