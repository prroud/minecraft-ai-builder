# Workflow and System Architecture

The MVP scope is defined in [Decision 4](decisions/04-blueprint-and-scope.md), and the target integration in [Decision 2](decisions/02-mod-architecture.md).

## Data flow

1. The user provides a request and constraints such as dimensions, style, palette, and required components.
2. The system normalizes the request and asks about consequential conflicts.
3. The planner returns a versioned blueprint, not thousands of block coordinates or executable code.
4. The validator checks the schema, limits, block IDs, and required features.
5. A deterministic compiler produces ordered block placements.
6. The user reviews a preview and confirms any world changes.
7. The executor places blocks in batches and reports progress or failures.

## Component boundaries

- **Planner:** interprets intent; it can be a base model, a fine-tuned model, or a deterministic test double.
- **Blueprint and validator:** independent of model provider and world code, with strict resource limits.
- **Compiler:** trusted code responsible for geometry, block states, and placement order.
- **World adapter:** schematic export for the first vertical slice, followed by server-side Fabric integration.

Network calls must not block game ticks. Treat prompts, model output, imported blueprints, and coordinates as untrusted data. Never execute model-generated code.

## Development sequence

Build the independent core and export path first, then establish a base planner and fine-tune it against the benchmark. Add the in-game UI and server-side placement after the schema and geometry pipeline are stable. This keeps geometry issues diagnosable without launching the mod.
