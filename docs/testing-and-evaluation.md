# Testing and Evaluation

Building generation has several kinds of correctness. A structure can be syntactically valid but visually poor, or attractive but miss requested constraints. Evaluate the planner, geometry compiler, integration, and human-perceived quality separately.

## 1. Unit tests for deterministic code

Test geometry primitives and constraints without calling a model:

- coordinate transforms, rotations, and origin offsets;
- wall, floor, roof, stair, window, and door placement;
- palette resolution and valid block states;
- bounding-box and maximum-volume enforcement;
- collision/overlap detection for rooms and components;
- schematic serialization and deserialization round trips.

Use small, hand-authored blueprints as fixtures. Include edge cases such as minimum dimensions, odd and even widths, maximum supported dimensions, and invalid coordinates.

## 2. Blueprint validation tests

Feed valid and deliberately malformed plans to the validator. Check that it rejects unknown fields, unsupported materials, impossible dimensions, missing required components, overlapping rooms, out-of-bounds positions, and excessive block counts. Verify that repairs are deterministic and never silently weaken a hard user constraint.

## 3. Prompt benchmark

Create a fixed set of prompts with expected constraints and levels of difficulty. Examples should cover:

- simple houses and towers;
- explicit dimensions and block palettes;
- multiple floors and named rooms;
- style combinations and fictional references;
- conflicting or underspecified requests;
- unusual shapes and optional interiors.

Run the same prompts multiple times and record model/provider/version, parameters, latency, token use, and output. Save a prompt and output hash so regressions can be compared. Do not use a single cherry-picked showcase prompt as the quality measure.

## 4. Automated metrics

Useful metrics include:

- schema-valid output rate;
- hard-constraint satisfaction rate (dimensions, requested features, palette);
- percentage of blocks inside the permitted bounding box;
- connectivity and enclosure checks where appropriate;
- invalid block/state rate;
- disconnected or floating component count;
- block count, generation latency, placement duration, and API cost.

Metrics should match the building category. A garden pavilion does not need the same enclosure test as a house. Automated tests cannot reliably determine whether a result captures an artistic style or resembles a specific reference.

## 5. In-game integration tests

In a disposable test world, verify placement origin, orientation, height limits, server tick impact, batching, cancellation, permission checks, protected-region behavior, undo, and recovery after disconnect or timeout. Test both a small build and a near-limit build. Confirm that import/export preserves block states in the supported toolchain.

## 6. Human evaluation

Ask reviewers to score a blind sample on visual coherence, prompt adherence, usability, and variety. Compare approaches with the same prompts and dimensions. Collect specific feedback (for example, roof proportions or room layout) rather than only a single overall rating. If possible, report mean scores and agreement between reviewers.

## 7. Suggested release gates

Before allowing placement in a real shared world, require:

- all plans pass schema and resource-limit validation;
- hard dimensions and allowed-block constraints are met;
- preview and confirmation work;
- placement failures are visible and recoverable;
- the test suite covers the supported version and integration path.

For a portfolio report, publish the benchmark prompts, evaluation rules, sample outputs, known limitations, and a small number of representative failures as well as successes.
