# Minecraft AI Builder

A Minecraft Java Edition tool that turns natural-language requests into validated, buildable architectural structures.

## Project direction

- The scope includes multiple architectural building types, not only houses. The initial system will support a bounded set of typologies and reusable architectural components before expanding further.
- A language model produces a versioned architectural blueprint. Trusted deterministic code validates the plan and compiles it into block placements.
- The first vertical slice runs outside the game and exports a structure for inspection. Fabric integration follows once the blueprint and geometry pipeline are stable.
- Fine-tuning the blueprint planner is part of the planned development path. The schema, benchmark, and licensed examples should be established early so fine-tuning targets measured needs.
- In-game construction requires preview, confirmation, limits, progress, and cancellation controls.

## Documentation

**The decision records in `docs/decisions/` are the source of project decisions.** They currently describe proposed baselines and should be updated as implementation choices are confirmed.

- [Generation approaches](docs/approaches.md) — rules, retrieval, and structured planning.
- [MVP scope and blueprint contract](docs/decisions/04-blueprint-and-scope.md)
- [Platform and Minecraft version](docs/decisions/01-platform-and-version.md)
- [Architecture and world integration](docs/decisions/02-mod-architecture.md)
- [Incremental building and undo](docs/decisions/03-incremental-building.md)
- [Evaluation, data, and cost controls](docs/decisions/05-validation-data-and-cost.md)
- [First vertical-slice plan](docs/next-steps.md)

Supporting references: [testing and evaluation](docs/testing-and-evaluation.md), [game integration](docs/game-integration.md), [data collection](docs/data-collection.md), and [fine-tuning cost and feasibility](docs/training-cost-and-feasibility.md).

The Python prototype supports cabins and open pavilions, including optional cabin levels, room dividers, and flat or gable roofs. The current deterministic geometry and validator regression checks are described in [geometry benchmark](docs/benchmark.md).

The first prompt planner is scoped to the frozen [blueprint schema v2](schemas/blueprint-v2.schema.json); its supported features and exclusions are recorded in [MVP scope and blueprint contract](docs/decisions/04-blueprint-and-scope.md).

The prompt-to-blueprint cases, held-out split, and planner response envelope are described in [prompt benchmark](docs/prompt-benchmark.md).

The local base-model evaluation command and scoring outputs are described in [baseline evaluation](docs/baseline-evaluation.md).

The separate SFT pilot and fresh holdout for a small LoRA experiment are described in [LoRA pilot data](docs/lora-pilot-data.md).

## Next milestone

The first implementation is a standalone Python prototype: generate a structure file from a hand-authored blueprint, then inspect it in a test world. See [Python prototype](docs/python-prototype.md) for setup and use. The [first vertical-slice plan](docs/next-steps.md) defines the broader sequence and acceptance criteria.
