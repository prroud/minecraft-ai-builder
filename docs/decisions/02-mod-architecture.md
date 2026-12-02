# Decision 2: Architecture and World Integration

**Status:** Proposed MVP architecture  
**Decision:** Keep the planning and geometry core independent from Minecraft classes. Validate it first through schematic export and a disposable test world, then connect it to a Fabric mod with server-authoritative placement.

## Components

1. **Planning interface:** accepts a normalized request and returns a versioned blueprint. Start with hand-authored fixtures and a deterministic fake; add a remote/local model behind the same interface.
2. **Blueprint validator/compiler:** validates untrusted data and compiles architectural components into ordered block placements.
3. **Export adapter:** writes a supported structure format for preview and testing. Keep format conversion outside the planner.
4. **Fabric interaction and placement:** captures requests, shows preview/progress, and schedules bounded block batches on the authoritative game side.
5. **Job state:** tracks ID, origin, progress, pause/resume/cancel, terminal status, and prior block states when undo is enabled.

## Multiplayer and model connectivity

The integrated server is authoritative in singleplayer. Multiplayer placement requires a server-side component and permission checks; a client-only mod must not assume it can edit a remote world. Network/model calls run asynchronously, with timeouts and bounded retries. Do not ship shared provider credentials in the mod jar or log secrets.

## Trust boundary

Prompts, model output, imported blueprints, and coordinates are untrusted. The model emits schema-constrained data, never executable Java, Python, shell commands, or unrestricted scripts. Trusted code validates bounds, block IDs and states before export or placement.

## In-game interaction loop

1. Select an origin and enter prompt plus bounded options.
2. Generate, validate, and compile a plan.
3. Preview its bounds, palette, block count, and occupied positions.
4. Require confirmation, then place in bounded batches with pause/cancel and optional undo.

Bedrock, multiple loaders/versions, hosted product operations, autonomous navigation, survival resource gathering, and arbitrary code execution remain out of MVP.
