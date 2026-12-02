# Decision 5: Evaluation, Fine-Tuning Data, and Cost Controls

**Status:** Proposed research and release plan  
**Decision:** Build a benchmark and a small licensed dataset early. Fine-tune the blueprint planner as a planned development stage, using evaluation results to shape the data and training targets. Keep deterministic geometry responsible for exact block construction.

## Evaluation benchmark

Prepare a fixed set of prompts across the supported architectural typologies. Include simple requests, explicit dimensions and palettes, multiple requirements, conflicting constraints, underspecified prompts, and style-inspired fictional references. Keep a held-out subset untouched while tuning prompts, rules, and the planner.

For every run, record (subject to privacy settings): model/provider and version, fine-tuning dataset and model version where applicable, normalized request, blueprint schema version, validation failures, repair count, latency, input/output token counts, estimated cost, placement duration, and a generated artifact or screenshot from a disposable test world.

## Metrics

Report separate scores rather than a single “quality” number:

- schema-valid blueprint rate;
- hard-constraint pass rate (dimensions, palette, required features);
- invalid block/state and out-of-bounds rates;
- structural checks appropriate to each typology (connectivity, enclosure, supported openings, level access);
- placement completion, cancellation, and recovery rates;
- model latency, total build time, token use, and cost per successful build;
- human ratings for coherence, style adherence, and usefulness.

Compare the base planner, fine-tuned planner, and other relevant variants on the same prompts and limits. Keep representative failures as regression cases.

## Data plan

Start with original structures created for the project, spanning the first supported typologies, dimensions, component types, palettes, and spatial arrangements. Use these as benchmark examples and reusable components, then curate prompt-to-blueprint examples for fine-tuning. For each structure, keep dimensions, orientation, palette, feature labels, source, creator, and rights information.

If adding community schematics, record provenance, license, attribution, source format, game version, and conversion warnings. Public download does not automatically grant permission to redistribute or train on a structure. Preserve originals, normalize copies, and check for duplicates and malformed data.

## Cost controls

- Enforce prompt, blueprint, volume, and output-size limits.
- Cap retries and repair calls; surface the reason when the cap is reached.
- Prefer a single structured planning call for simple builds; add a second call only when evaluation shows it helps.
- Track training and inference costs, including data preparation and evaluation effort.
- Track cost per successful build, not just cost per model call.
- Keep a provider-independent planning interface so providers and model versions can change without redesigning the mod.

Calculate the budget using current provider pricing and a concrete fine-tuning plan when implementation begins; rates and availability change. Include data preparation, labeling, experiments, hosting, and maintenance in addition to compute.

## Privacy and retention defaults

Send only the prompt and options needed for planning. Do not upload nearby world chunks, screenshots, player identity, or chat history by default. Explain if a remote provider receives prompts. Keep logs minimal, avoid storing credentials, and offer a local or mock planner for development and tests.

## Fine-tuning and architecture decision gate

Fine-tuning is part of the planned development path. First establish a measurable base planner and a stable blueprint schema; use benchmark failures to choose examples, labels, and training objectives. If plans misunderstand requirements, improve the prompt-to-blueprint training set. If plans are sound but geometry is poor, improve the compiler. If variety remains limited, investigate more components or template retrieval. Consider voxel generation only as a separate research direction if evaluations show a spatial-generation gap and a credible licensed dataset is available.
