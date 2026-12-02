# Generation Approaches

This document compares ways to turn natural-language requests into Minecraft architecture. The approaches can be combined.

## 1. Deterministic procedural generation

A program interprets a compact building specification and constructs geometry from explicit rules. For example, a typology can define a footprint, levels, structural supports, facade openings, and a roof or upper silhouette. A language model can translate free-form text into parameters, while the geometry remains deterministic.

**Advantages**

- Predictable output and straightforward debugging.
- Easy to enforce dimensions, palettes, structural constraints, and safety limits.
- Reusable components support multiple typologies and variations.
- Geometry failures can be fixed directly in code.

**Disadvantages**

- Results can look repetitive or formulaic.
- New architectural features require implementing and evaluating new rules.
- Detailed or unusual designs are difficult to express with a small fixed component library.

**Good fit:** the geometry and validation layer in every MVP approach.

## 2. Template retrieval and adaptation

The system searches a curated collection of structures or components, selects a close match, then adapts dimensions, materials, orientation, or details. Tags and metadata can support retrieval; embeddings or a language model can map prompts to the catalog.

**Advantages**

- Preserves architectural coherence when the catalog contains a suitable example.
- Provides reusable structures and components across supported typologies.
- Recoloring and other bounded adaptations can be deterministic.

**Disadvantages**

- Quality and variety depend on catalog coverage.
- Scaling may distort proportions, spaces, stairs, and functional blocks.
- Licensing, attribution, format compatibility, and game-version metadata must be managed.

**Good fit:** an addition for recognizable building families or for improving variety after the baseline is measured.

## 3. Fine-tuned language model for structured blueprints

A language model converts the prompt and bounded options into a versioned architectural plan. The blueprint can describe dimensions, levels, spaces, materials, facade features, roof type, and component relationships. Fine-tuning on curated prompt-to-blueprint examples adapts the planner to the project schema and supported typologies. A deterministic compiler then derives blocks.

**Advantages**

- Handles varied wording, styles, and combinations of requirements.
- Fine-tuning can align output with the project schema and recurring architectural patterns.
- Structured output can be validated and corrected before reaching the world.
- Planner and block-placement implementation evolve independently.

**Disadvantages**

- Plans can be inconsistent, incomplete, or geometrically impossible.
- Data quality, licensing, schema stability, and evaluation directly affect fine-tuning quality.
- Results can vary between runs and depend on model availability and latency.
- The model may not know version-specific block IDs or states unless constrained.

**Good fit:** the planned blueprint-planning approach, paired with a strict schema, deterministic geometry, validation, and preview.

## 4. Constrained construction tools

The planner selects from allowlisted operations such as `make_room`, `add_gable_roof`, or `place_window_row`. The operations are interpreted by trusted code; unrestricted generated programs are never executed.

**Advantages**

- Can express composition and conditional details compactly.
- Reusable operations make plans easier to inspect and revise.
- Fits a later tool-calling planner that can refine a design.

**Disadvantages**

- Requires a carefully bounded domain-specific interface.
- Invalid operation order or arguments still need validation.
- Adds debugging complexity compared with a declarative blueprint.

**Good fit:** a later iteration if evaluation shows that structured blueprints are too restrictive.

## Recommended progression

Build the blueprint schema, deterministic compiler, and benchmark first. Establish a base-planner baseline, curate licensed prompt-to-blueprint data, and fine-tune the planner against the supported typologies. Add retrieval or new procedural components when evaluation identifies a quality gap. Keep direct voxel generation as a separate research direction rather than a dependency of the initial product.
