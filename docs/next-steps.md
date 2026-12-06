# First Vertical-Slice Plan

## Goal

Go from a blueprint to an inspectable architectural structure without depending on a model or a running server. This stage validates the data contract and geometry before building the Fabric interface. Use one representative typology for the first end-to-end example; keep the schema and component model general enough for other building types.

## Sequence

1. **Define the blueprint contract** — complete. Schema v2 is frozen in `schemas/blueprint-v2.schema.json`; it covers the current cabin and open pavilion compiler, with semantic constraints in the Python validator.
2. **Prepare the prompt benchmark** — fixed development and held-out cases now cover supported requirements, soft style choices, missing information, conflicting constraints, and unsupported features. See [prompt benchmark](prompt-benchmark.md).
3. **Implement the validator and geometry** — the initial Python implementation checks the schema and bounds, then compiles a deterministic floor, walls, door, windows, and flat roof.
4. **Export the structure** — the current exporter writes Java structure NBT; usage and import steps are in [Python prototype](python-prototype.md).
5. **Inspect it in a test world** — confirmed by the user for `build/pavilion.nbt` and `build/open-pavilion.nbt`; exact game version and visual notes are not recorded.
6. **Run the geometry benchmark** — implemented for cabins and pavilions at multiple sizes and palettes, with invalid blueprint regression fixtures. See [geometry benchmark](benchmark.md).
7. **Measure and fine-tune the planner** — first evaluate a base model on the fixed prompt benchmark, then curate separate licensed training examples and compare the fine-tuned model on the untouched holdout.

## Acceptance criteria

- A representative structure fits the declared limits and respects its palette and required features.
- Invalid and over-limit blueprints are rejected with a clear reason.
- The same valid blueprint produces an identical result.
- The exported structure opens in the target tool or test world with correct blocks and orientation.
- Valid examples and rejected validator cases are saved as regression fixtures and pass the geometry benchmark.
- The benchmark and data split are documented so base and fine-tuned planners can be compared fairly.

## After this stage

Expand supported typologies and components based on benchmark results, then connect the planner and export pipeline to Fabric: preview, confirmation, incremental placement, permission checks, cancellation, and undo where prior states are captured.
