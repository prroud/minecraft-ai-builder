# Training Cost and Feasibility

## Start without training

For an initial text-to-building system, use an existing language model to interpret the request and emit a bounded blueprint. Generate the actual geometry with ordinary code. This avoids paying to train a model before there is evidence that training is necessary.

Inference cost is separate from training cost. With a hosted API, each planning or repair call is billed according to the provider's current input/output pricing. With a local model, there may be no per-call API charge, but hardware, setup, throughput, and model-quality tradeoffs remain. Pricing changes; use the selected provider's current calculator or rate card for any project budget. [OpenAI API pricing](https://developers.openai.com/api/docs/pricing)

As an illustration only, at a rate of $0.40 per million input tokens and $1.60 per million output tokens, a request using 2,000 input tokens and 5,000 output tokens costs about $0.0088 for that model call. A second planning, repair, or vision call adds cost. Actual token use depends on prompts, blueprint size, retries, and model choice.

## What training would involve

Training a specialized model is not just a GPU bill. The work includes:

1. defining a stable representation for structures and prompts;
2. obtaining and licensing data;
3. parsing many structure formats and Minecraft versions;
4. normalizing block IDs, states, palettes, orientation, and origins;
5. filtering corrupted, incomplete, duplicate, or low-quality examples;
6. constructing text/structure pairs or other conditioning labels;
7. building training, validation, and test splits without near-duplicate leakage;
8. training and tuning a model suited to sparse 3D data;
9. evaluating geometric validity, prompt adherence, and visual quality;
10. hosting and maintaining inference after training.

For fine-tuning a text model, the training target should usually be a compact, consistent blueprint or calls to a safe geometry DSL, not a raw dump of every block. Fine-tuning cannot compensate for a poorly normalized dataset or an output representation that is too large and ambiguous.

For voxel generation, compute needs depend heavily on grid size, sparsity representation, model architecture, data volume, and number of experiments. It would be misleading to give a single training price without those choices. A small research prototype may fit on rented or local GPU hardware; a reliable high-quality model can require repeated experiments and substantially more resources. Storage, preprocessing, and human data review can dominate early effort.

## Main cost drivers

- Number and quality of examples, and whether they include useful descriptions.
- Structure dimensions and representation (dense voxels versus sparse blocks or tokens).
- Model size, context length, batch size, and resolution.
- Number of training and hyperparameter experiments.
- GPU memory and rental duration, storage, and data transfer.
- Human time for cleaning, labeling, licensing review, and evaluation.
- Inference cost, hosting, and the need to support multiple game versions.

## A sensible decision rule

First establish a baseline using a general LLM, retrieval, and deterministic geometry. Build an evaluation set and classify failures. Consider fine-tuning only if failures are repeated and can plausibly be fixed by examples (such as consistently mapping prompts to the desired blueprint schema). Consider voxel-model training only if the core gap is spatial generation quality that rule-based geometry and retrieved templates cannot solve, and there is a credible data pipeline.

Do not train a model solely to make the project appear more like an AI project. A well-engineered system with measured quality and an honest cost comparison is a stronger engineering result.
