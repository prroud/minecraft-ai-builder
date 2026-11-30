# Decision 2: Mod Architecture and World Integration

**Status:** Proposed MVP architecture  
**Decision:** A Fabric mod with an in-game prompt/controls and server-authoritative block placement. The planner is accessed behind a service interface.

## Main components

1. **Client interaction:** a command and/or small screen captures the prompt and options, displays job progress, and provides pause, resume, cancel, preview, and confirmation controls.
2. **Planning service interface:** accepts a normalized request and returns a versioned blueprint. An implementation can call a remote model backend; a deterministic fake implementation supports development and tests.
3. **Blueprint validator/compiler:** runs trusted code to validate limits and compile architectural components into ordered block placements.
4. **Placement coordinator:** schedules placements on the authoritative game side in bounded batches and reports progress to the client.
5. **Job/undo state:** tracks the job ID, origin, progress, prior block states when undo is enabled, and terminal status.

## Multiplayer and singleplayer

In singleplayer, the integrated server is still the authority for world changes. In multiplayer, the server must have the mod (or a compatible server-side component) and enforce permissions and world limits. A client-only mod must not assume it can place blocks in a remote world. The MVP should document that multiplayer use requires server installation and authorization.

## Model connectivity

Keep provider calls out of the game tick thread. The mod should submit an asynchronous job, handle timeout/rate-limit/network failures, and return a validated plan to the game-side coordinator. Do not ship a shared provider secret inside the mod jar. Use a backend or an explicit user-configured credential approach; never log credentials.

Model calls should be replaceable. Define an interface around planning so that tests can supply fixed output, and so a local model or another provider can be evaluated later without rewriting the world integration.

## Trust boundary

Treat prompts, model output, imported blueprints, and user-selected coordinates as untrusted. Never execute model-generated Java, Python, shell commands, or unrestricted scripts. The model emits data in a schema; trusted code validates the schema and constructs block states from an allowlist/registry lookup.

## MVP interaction loop

1. Player runs a build command while looking at or selecting a placement origin.
2. The mod requests a prompt and bounded options (dimensions, style, palette, and required features).
3. The planner returns a blueprint; the validator reports errors or produces a compiled plan.
4. The mod previews the bounding box, palette, block count, and affected blocks.
5. The player confirms placement.
6. The placement coordinator builds incrementally and exposes pause/resume/cancel.
7. The player can undo the job if the configured undo snapshot is still available.

## Explicitly out of MVP scope

Bedrock support, a standalone hosted product, multi-loader support, arbitrary code execution, autonomous navigation, resource gathering, and guaranteed compatibility with every server protection plugin. These can be reconsidered after the single-version Fabric flow works.
