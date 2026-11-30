# Decision 5: Evaluation, Data, and Cost Controls

**Status:** Proposed research and release plan  
**Decision:** Do not train a custom model for the MVP. Build a benchmark and small licensed dataset first; use those to decide whether retrieval, better rules, fine-tuning, or voxel generation is justified.

## Evaluation benchmark

Prepare a fixed set of prompts for small houses. Include simple requests, explicit dimensions and palettes, multiple requirements, conflicting constraints, underspecified prompts, and style-inspired fictional references. Keep a held-out subset untouched while tuning prompts and rules.

For every run, record (subject to privacy settings): model/provider and version, normalized request, blueprint schema version, validation failures, repair count, latency, input/output token counts, estimated cost, placement duration, and a generated artifact or screenshot from a disposable test world.

## Metrics

Report separate scores rather than a single “quality” number:

- schema-valid blueprint rate;
- hard-constraint pass rate (dimensions, palette, required features);
- invalid block/state and out-of-bounds rates;
- structural checks appropriate to houses (connectivity, enclosure, supported openings);
- placement completion, cancellation, and recovery rates;
- model latency, total build time, token use, and cost per successful build;
- human ratings for coherence, style adherence, and usefulness.

Compare variants on the same prompts and limits. Keep representative failures as regression cases.

## Data plan

Start with a small collection of original structures created for the project, spanning footprints, roof types, palettes, and room arrangements. Use these as benchmark examples and reusable components before treating them as training examples. For each, keep dimensions, orientation, palette, feature labels, source, creator, and rights information.

If adding community schematics, record provenance, license, attribution, source format, game version, and conversion warnings. Public download does not automatically grant permission to redistribute or train on a structure. Preserve originals, normalize copies, and check for duplicates and malformed data.

## Cost controls

- Enforce prompt, blueprint, volume, and output-size limits.
- Cap retries and repair calls; surface the reason when the cap is reached.
- Prefer a single structured planning call for simple builds; add a second call only when evaluation shows it helps.
- Cache or reuse deterministic results where appropriate, while making user-specific data handling explicit.
- Track cost per successful build, not just cost per model call.
- Keep a provider-independent planning interface so API prices or availability can change without redesigning the mod.

Calculate budget using current pricing when implementation begins; rates and model availability change. No training budget is needed for the MVP. Future fine-tuning would add dataset preparation, labeling, experiments, hosting, and maintenance in addition to compute. A voxel-generation model has a different and significantly larger data/engineering burden; estimate it only after a baseline and data inventory exist.

## Privacy and retention defaults

Send only the prompt and options needed for planning. Do not upload nearby world chunks, screenshots, player identity, or chat history by default. Explain if a remote provider receives prompts. Keep logs minimal, avoid storing credentials, and offer a local/mock planner for development and tests.

## Decision gate for custom training

Do not train until benchmark failures show a repeatable issue that training can plausibly fix. If plans misunderstand language, investigate examples or fine-tuning. If plans are good but block geometry is poor, fix the compiler. If plans and compiler are structurally sound but visual variety remains limited, investigate templates/retrieval. Consider voxel generation only for a demonstrated spatial-generation gap and a credible licensed dataset.
