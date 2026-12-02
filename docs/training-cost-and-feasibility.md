# Fine-Tuning Cost and Feasibility

The project fine-tuning plan and evaluation gates are defined in [Decision 5](decisions/05-validation-data-and-cost.md). This page summarizes the expected model-development path.

## Planned approach

Use a general language model to establish a measurable baseline that maps prompts to compact architectural blueprints. Fine-tune the planner on curated prompt-to-blueprint examples once the schema is stable. Keep exact geometry, block-state construction, and safety enforcement in deterministic code.

Fine-tuning requires a stable representation, licensed and normalized structures, high-quality labels, duplicate-safe data splits, experiments, and evaluation. Training cost includes data preparation, annotation, compute, model hosting, and maintenance. Inference cost depends on provider, model, prompt and response size, and retries; check current rates when preparing a budget.

## Evaluation gate

Measure baseline performance first so the fine-tuned model has a meaningful comparison. Use errors to improve the dataset and training objective when the planner misses requirements. Fix geometry failures in the compiler; use reusable components or retrieval when visual variety is limited. Treat voxel generation as a separate research direction requiring its own evidence and data plan.
