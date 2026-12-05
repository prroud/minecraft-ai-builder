# First Vertical-Slice Plan

## Goal

Go from a blueprint to an inspectable architectural structure without depending on a model or a running server. This stage validates the data contract and geometry before building the Fabric interface. Use one representative typology for the first end-to-end example; keep the schema and component model general enough for other building types.

## Sequence

1. **Define the blueprint contract** — schema version, dimensions, palette, openings, roof/covering, and orientation. The first concrete JSON example is in `examples/pavilion.json`.
2. **Implement the validator and geometry** — the initial Python implementation checks the schema and bounds, then compiles a deterministic floor, walls, door, windows, and flat roof.
3. **Export the structure** — the current exporter writes Java structure NBT; usage and import steps are in [Python prototype](python-prototype.md).
4. **Inspect it in a test world** — confirm dimensions, appearance, and import behavior. Save a screenshot and known issues.
5. **Create a cross-typology prompt benchmark** — define a small fixed set of requirements covering the intended range. Initially evaluate hand-authored blueprints and the compiler; add planner outputs after the schema stabilizes.
6. **Prepare the fine-tuning dataset** — curate licensed structures and prompt-to-blueprint examples, including splits and evaluation labels. Fine-tune and compare against the measured base planner.

## Acceptance criteria

- A representative structure fits the declared limits and respects its palette and required features.
- Invalid and over-limit blueprints are rejected with a clear reason.
- The same valid blueprint produces an identical result.
- The exported structure opens in the target tool or test world with correct blocks and orientation.
- At least one valid example and one rejected case are saved as regression fixtures.
- The benchmark and data split are documented so base and fine-tuned planners can be compared fairly.

## After this stage

Expand supported typologies and components based on benchmark results, then connect the planner and export pipeline to Fabric: preview, confirmation, incremental placement, permission checks, cancellation, and undo where prior states are captured.
