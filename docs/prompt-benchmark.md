# Prompt-to-Blueprint Benchmark

This benchmark measures the planner separately from the geometry compiler. It uses schema-v2 blueprint targets and includes both requests that can be compiled and requests that require clarification.

## Files and splits

- `benchmarks/prompts/development.json` is for prompt and planner iteration.
- `benchmarks/prompts/holdout.json` is reserved for final comparisons. Do not use its prompts, labels, or failures to tune the planner.
- Neither split is a fine-tuning dataset. Future training examples must be maintained separately and must not copy benchmark prompts or near-duplicate designs.

The initial set has 10 development cases and 8 holdout cases. Each case has a unique ID and family. Related paraphrases must stay in the same split; the first set intentionally avoids paraphrase duplicates.

Check corpus integrity from the repository root:

```powershell
python -m mc_builder.prompt_benchmark
```

This verifies IDs and split families and validates every expected generation blueprint with the schema-v2 semantic validator. It does not call a model or score generated output.

## Case format

Each case contains a Polish prompt, structured options, the expected decision (`generate` or `clarify`), and either a partial canonical schema-v2 blueprint or clarification reason tags. The model response shape is fixed by [planner response v1](../schemas/planner-response-v1.schema.json): a generation response wraps a schema-v2 blueprint, while a clarification response contains reason codes and user-facing questions. In expected blueprints, omitted `roof_shape`, `levels`, and `room_dividers` mean the schema-v2 defaults (`flat`, `1`, and `[]`); the generated `name` is ignored in structural comparison. Structured options are explicit request inputs and may constrain dimensions or choose materials.

This benchmark does not establish product defaults. If a hard value required by schema v2 (dimensions or material roles) is absent from both the prompt and options, the expected decision is to ask. Conflicting prompt and option values, infeasible dimensions, and unsupported hard features are also clarification cases. Style preferences are scored separately as soft targets and do not override hard constraints.

For the first local base-model run, use the fixed [baseline evaluation procedure](baseline-evaluation.md). Its system prompt and decoding settings are held constant across both splits.

## Scoring protocol

For generation cases, score separately:

1. valid schema-v2 JSON and semantic validator acceptance;
2. building type, dimensions, and every explicitly specified material or feature;
3. unsupported-field and unrequested-feature rates;
4. soft style fit, using human review rather than exact blueprint equality.

For clarification cases, score whether the planner asks instead of silently emitting a blueprint that violates or guesses a hard requirement, and whether it identifies the relevant reason. Do not collapse these measures into one quality score. Keep per-case output, model/version, decoding settings, latency, token counts, and validator errors for later base-vs-finetuned comparisons.

The holdout split is intended for final reporting only. If its labels or prompts are used to change prompts, examples, or training, retire it and create a new untouched split before reporting comparisons.

The original holdout was used in the Qwen3.5-9B baseline. A replacement holdout and separate SFT pilot are prepared in [LoRA pilot data](lora-pilot-data.md); do not reuse the original split for tuned-model reporting.
