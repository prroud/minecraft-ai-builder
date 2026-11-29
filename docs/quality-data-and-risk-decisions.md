# Quality, Data, and Risk Decisions

This document describes how to decide whether the system is good enough, what data would improve it, and which risks need to be handled before real-world use.

## 1. Define quality as several separate outcomes

“Looks good” is not a single metric. Evaluate at least these dimensions independently:

- **Instruction adherence:** requested dimensions, features, rooms, and materials are present.
- **Structural validity:** components are within bounds, connected as intended, and not obviously malformed.
- **Visual coherence:** proportions, facade, roof, and palette make sense to a human reviewer.
- **Usefulness:** the result can be placed and edited without excessive manual repair.
- **Operational reliability:** generation, preview, and placement finish without corrupting or unexpectedly changing the world.

Some properties can be checked automatically, such as dimensions and material presence. Style, recognizability, and aesthetic quality need human review or carefully validated reference-based metrics.

## 2. Create an evaluation set before tuning prompts

Write a fixed prompt set with expected hard constraints and example difficulty levels. Include straightforward requests, combined requirements, odd dimensions, conflicting constraints, underspecified prompts, and named fictional references. Keep a held-out portion unchanged while tuning prompts or rules to avoid optimizing only for familiar examples.

Record model/provider and version, generation settings, prompt, normalized request, blueprint, errors, latency, token use, and output artifact. Where possible, keep representative failures as regression cases.

## 3. Decide how much human judgment is available

Automated checks can reject invalid outputs cheaply, but visual review is needed to assess style and coherence. A small project can use a structured review form and a handful of raters. Ask reviewers to score separate attributes and note specific issues, rather than relying only on “good/bad.” Compare methods using identical prompts and scale limits.

For public project claims, report the evaluation set and failure rate. Do not present only hand-selected successes as evidence of general performance.

## 4. Choose a data strategy that matches the model

Different approaches need different examples:

- A **rule-based generator** needs handcrafted components and test cases, not a large training corpus.
- A **retrieval system** needs well-described, legally usable schematics with searchable metadata.
- An **LLM blueprint planner** benefits from prompt-to-plan examples, especially for repeated schema or constraint failures.
- A **voxel model** needs normalized structures and enough diversity for the target categories, plus meaningful conditioning labels.

For an MVP, a small curated collection of original structures can act as templates and a benchmark before it is used for training. This reveals missing categories and labeling needs while avoiding premature model work.

## 5. Preserve provenance and licensing

For every external structure, record its source, creator where known, license, attribution requirement, retrieval date, format, and allowed use. Public availability does not itself grant permission to redistribute or train on a structure. Exclude unclear material from datasets intended for redistribution or model training until its status is resolved.

Keep original files and normalized derivatives separate. Record converter versions and warnings so the dataset can be rebuilt and audited.

## 6. Prevent low-quality data from misleading training

Normalize orientation, origin, dimensions, block states, and air semantics. Detect exact and near duplicates; split by source, creator, or structure family so near-copies do not leak between training and test sets. Inspect samples in a renderer or Minecraft. Filter corrupt, incomplete, unreasonably large, or malformed structures and keep a record of filtering decisions.

When collecting user corrections, store the original output, edited version, and reason for the edit separately. A modified structure without its prompt and edit rationale is ambiguous training data. Obtain appropriate consent and avoid retaining world/player details that are not needed.

## 7. Decide when training is justified

Training should follow evidence, not precede it. First measure a baseline using a general LLM, deterministic geometry, and optionally retrieval. Group failures by cause:

- If the model misunderstands the request, better clarification, prompt examples, or fine-tuning may help.
- If the plan is valid but geometry is poor, improve the deterministic compiler or add components.
- If the output is spatially incoherent despite a good representation and compiler, investigate learned 3D generation.
- If the plan is good but world placement fails, invest in integration and recovery rather than model training.

This diagnosis helps avoid spending on data and compute to solve the wrong layer of the system.

## 8. Establish privacy and safety expectations

Users should know whether prompts or world context go to a hosted model, what is logged, and how long artifacts are retained. Do not transmit screenshots or nearby world regions unless the feature needs them and the user understands that behavior. Before placement, show the affected region and require appropriate permission. Use conservative volume limits and provide cancellation and recovery behavior.

## Recommended first evaluation and data plan

1. Create a small original house set with varied footprints, palettes, roof types, and interiors.
2. Write a fixed prompt benchmark and define expected hard constraints for each prompt.
3. Run an untrained LLM blueprint baseline with deterministic geometry.
4. Measure validity, constraint adherence, visual quality, latency, and API use.
5. Inspect failure clusters and only then decide whether to add templates, improve rules, collect labels, or train a model.
