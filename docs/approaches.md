# Generation Approaches

This document compares practical ways to turn a natural-language building request into a Minecraft structure. The approaches can be combined; they are not mutually exclusive.

## 1. Rule-based procedural generation

A conventional program interprets a compact building specification and constructs geometry using explicit rules. For example, a house generator can choose a footprint, create a foundation and walls, place windows at regular intervals, and select a roof generator based on the requested style. A language model may optionally translate free-form text into parameters, while the geometry itself remains deterministic.

**Advantages**

- Predictable output and straightforward debugging.
- Easy to enforce dimensions, palettes, structural constraints, and safety limits.
- No model training is required; generation can run locally and cheaply.
- A small number of reusable primitives can produce many variations.

**Disadvantages**

- Results can look repetitive or formulaic.
- Supporting a new architectural feature requires implementing rules for it.
- Natural-language interpretation still needs either carefully designed parsing or an LLM.
- Detailed fictional buildings are hard to represent with a small fixed template library.

**Good fit:** a first playable prototype, constrained building categories, or a dependable geometry layer beneath more flexible planning.

## 2. Template retrieval and adaptation

The system searches a curated collection of templates or schematics, selects a close match, then adapts dimensions, materials, orientation, or details. Search can use tags and metadata first; embeddings or an LLM can help map a prompt to the catalog.

**Advantages**

- High visual quality when the catalog contains a suitable structure.
- Easier to preserve architectural coherence than generating every block independently.
- Existing schematics can provide useful examples and reusable substructures.
- Adaptations such as recoloring or scaling can be implemented deterministically.

**Disadvantages**

- Quality and variety are bounded by catalog coverage.
- Scaling a structure may distort proportions, rooms, stairs, and functional blocks.
- Licensing, attribution, format compatibility, and Minecraft-version metadata must be managed.
- A close match may still fail unusual constraints in the prompt.

**Good fit:** recognizable building families, examples for retrieval-augmented generation, and a hybrid system that uses templates as starting points.

## 3. LLM-generated structured blueprint

A general-purpose language model converts the prompt into a bounded, machine-readable plan. The plan can describe dimensions, floors, rooms, materials, facade features, roof type, and relationships between components. A deterministic compiler then turns that plan into blocks. The model should describe architecture at a useful level of abstraction, rather than emit an enormous list of individual block coordinates.

**Advantages**

- Strong at interpreting varied wording, style requests, and combinations of constraints.
- Avoids training a domain-specific model for an initial release.
- Structured output can be validated and corrected before it reaches the world.
- The planner and block-placement implementation can evolve independently.

**Disadvantages**

- Plans can be inconsistent, incomplete, or geometrically impossible.
- Large coordinate-level outputs consume tokens and are more error-prone.
- Results can vary between runs and depend on model availability and latency.
- A model may not know exact Minecraft block identifiers, states, or version-specific behavior unless constrained.

**Good fit:** the recommended MVP approach, paired with a strict schema, procedural geometry, validation, and a preview/approval step.

## 4. LLM-generated construction code

The model writes a small program or calls a limited set of geometry tools (for example, `make_room`, `add_gable_roof`, or `place_window_row`). The program is executed in a sandbox or interpreted by a restricted command runner to create the structure.

**Advantages**

- Can express composition and conditional detail more flexibly than a flat blueprint.
- Reusable operations can make plans shorter and easier to inspect.
- Fits naturally with a tool-calling agent that plans, inspects, and revises.

**Disadvantages**

- Executing arbitrary generated code is unsafe; unrestricted code execution should be avoided.
- Programs may loop excessively, exceed bounds, or call tools in invalid orders.
- Debugging a generated program adds complexity to an already probabilistic system.
- A restricted domain-specific language still needs to be designed and maintained.

**Good fit:** a later iteration using a small declarative DSL or allowlisted geometry tools, not arbitrary Python/Java execution.

## 5. Direct voxel generation by a trained model

A 3D generative model predicts a voxel grid, sparse set of blocks, or sequence of structure tokens from text or a latent representation. Models can include autoregressive transformers, voxel diffusion, or a learned latent representation. Minecraft-specific research has explored both LLM-to-intermediate-representation pipelines and learned voxel generation.

**Advantages**

- Can learn spatial patterns and produce forms that are not explicitly encoded as rules.
- Potentially offers a distinctive research contribution if the dataset and evaluation are strong.
- A compact model may eventually generate offline without per-request API calls.

**Disadvantages**

- Requires a large, normalized dataset and significant data engineering.
- Three-dimensional outputs are large and sparse; naive grids waste capacity on air.
- Structural validity, interiors, block states, and fine prompt adherence are difficult.
- Training and evaluation are substantially more involved than using a general LLM.
- An impressive model result is not guaranteed even after substantial compute and data work.

**Good fit:** a research extension once a baseline exists and there is a concrete failure mode that learned voxel generation could address.

## Recommended progression

Start with an LLM that emits a constrained architectural specification, then use deterministic generators and validators to produce the blocks. Add retrieval from a licensed schematic/template catalog if coherence or recognizable styles are weak. Consider fine-tuning or voxel generation only after building a benchmark and collecting examples that demonstrate a clear need.
