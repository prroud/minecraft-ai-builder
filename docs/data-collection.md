# Data for Generation and Fine-Tuning

The project data plan is defined in [Decision 5](decisions/05-validation-data-and-cost.md). Build the benchmark and a carefully licensed fine-tuning dataset around the blueprint representation and supported architectural typologies.

## Minimum structure metadata

- provenance, creator, license, and permitted uses;
- Minecraft version, source format, conversion tool, and warnings;
- dimensions, orientation, palette, block states, and architectural features;
- building typology and component labels;
- prompt and expected hard constraints for benchmark examples.

Keep original files separate from normalized copies. Detect duplicates, visually inspect samples, and split by source or building family so close variants do not leak across training and evaluation. Public availability does not grant permission to redistribute or train on a structure.

## Fine-tuning examples

Pair prompts with validated, compact blueprints rather than raw block dumps. Record whether labels are human-authored, model-generated, or repaired. Preserve the original output and each correction with its reason; exclude ambiguous or low-quality pairs. Keep a held-out test set untouched while tuning prompts, compiler rules, and training data.
