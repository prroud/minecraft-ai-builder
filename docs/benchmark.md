# Geometry benchmark

The first benchmark is a fixed set of hand-authored blueprints. It checks the deterministic geometry layer before a language model is involved.

## Run it

From the repository root:

```powershell
python -m mc_builder.benchmark
```

Valid cases are listed in `benchmarks/cases.json`; the corresponding example blueprints are in `examples/`. Invalid input regression fixtures are in `examples/invalid/`.

## What it checks

For every case, the runner verifies that the blueprint loads, the type and dimensions match the case, repeated compilation is identical, positions are unique and inside the declared bounds, and the expected block count is stable.

It also checks type-specific geometry and confirms malformed blueprints are rejected with clear errors:

- **Cabin:** a two-part front door, two correctly placed side windows, and a closed back wall.
- **Pavilion:** four corner supports with open sides.
- **Cabin:** optional interior levels, room dividers, and flat or gable roof profiles.
- **Both:** complete floor, expected roof shape, and bounded, unique placements.

The valid cases cover both initial types at multiple sizes and material palettes, including a two-level gabled cabin with a divider. Invalid fixtures cover excessive levels, unsupported roof types, duplicate room dividers, the retired schema v1, and unknown fields. This benchmark measures compiler correctness and validator regressions. It does not measure AI prompt quality; that belongs in the prompt benchmark planned as the next project step.
