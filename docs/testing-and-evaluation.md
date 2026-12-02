# Testing and Evaluation

Benchmark assumptions and metrics are defined in [Decision 5](decisions/05-validation-data-and-cost.md). This page is a concise checklist of test layers.

## Layers

1. **Deterministic code:** coordinates, rotations, roofs, openings, palettes, and limits; use hand-authored blueprints as fixtures.
2. **Validator:** valid and deliberately malformed blueprints; ensure repairs never weaken user constraints.
3. **Export/import:** round trips, orientation, block states, and structure bounds.
4. **In-game integration:** in a test world, check limits, permissions, batching, cancellation, undo, and partial failures.
5. **Planner quality:** a fixed cross-typology prompt benchmark, automated hard-constraint checks, and separate human ratings for coherence and style adherence.
6. **Fine-tuning evaluation:** compare base and fine-tuned planners on identical held-out prompts and report validity, adherence, latency, and cost.

Before enabling placement in a shared world, require a working preview, validation of all hard constraints, and visible, recoverable failure states.
