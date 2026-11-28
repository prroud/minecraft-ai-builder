# Workflow and System Architectures

## High-level workflow

1. **Capture the request.** Accept a prompt plus explicit options such as width, depth, height, style, palette, terrain behavior, and whether to include an interior.
2. **Normalize requirements.** Convert units and defaults into a canonical request. Detect contradictions and ask for clarification when necessary.
3. **Plan the structure.** Generate a versioned blueprint containing dimensions, floors, rooms, materials, features, and relative positions.
4. **Validate the plan.** Check the schema, supported blocks, world-height and volume limits, coordinate bounds, room overlaps, required features, and structural rules.
5. **Compile geometry.** Convert high-level components into block placements using deterministic primitives and style rules.
6. **Repair or reject.** Apply safe automatic corrections for known issues. If required constraints remain unsatisfied, regenerate a bounded number of times or return an actionable error.
7. **Preview and approve.** Show a schematic, ghost preview, or summary of the affected region and block count. Require explicit confirmation before modifying a shared world.
8. **Place the structure.** Paste a schematic or place blocks in controlled batches, with progress reporting and cancellation where possible.
9. **Verify and record.** Compare the resulting region with the intended plan, record errors and user feedback, and retain only data that is appropriate to store.

## Suggested blueprint boundary

Keep the model output smaller than the final block list. One possible specification includes:

- schema version and requested bounding dimensions;
- a palette of allowed Minecraft block identifiers;
- floors and room rectangles with relative coordinates;
- wall, floor, roof, window, and door component descriptions;
- style tags and required features;
- optional annotations for entrance, orientation, and intended use.

The application should derive exact coordinates and block states in trusted code. Validate every field and impose maximum dimensions, block counts, and generation time. Treat model output as untrusted data.

## Architecture A: In-game client mod with a remote service

The mod collects the prompt, displays progress and preview controls, then calls a backend service. The backend handles model credentials, planning, validation, and possibly compilation. It returns a blueprint or schematic for the client/server integration to apply.

**Strengths:** polished in-game experience; API secrets remain on the server; model logic can be updated without distributing a new mod.

**Costs:** requires a backend, authentication, network error handling, and compatibility work for both mod and service. A client-only mod cannot safely change blocks on a multiplayer server without server authority and permission.

## Architecture B: Server plugin plus backend

A Paper-style server plugin exposes commands or a GUI, checks permissions, obtains a plan from a backend, and applies the structure on the authoritative server. The model provider can be called directly by a private server or through a separate service.

**Strengths:** authoritative world edits, permission checks, multiplayer support, and a natural place to rate-limit or queue large builds.

**Costs:** tied to a server platform and Minecraft version; blocking network calls must not stall the game thread; plugin APIs and model credentials need careful handling.

## Architecture C: External web/desktop planner with schematic export

A web or desktop application accepts prompts and produces a preview plus a `.schem` or another supported structure file. The user imports or pastes the file using an in-game tool.

**Strengths:** fastest way to validate the AI and geometry pipeline without first building a full mod; clean separation from game runtime; easy to compare and archive outputs.

**Costs:** extra import step; format and version compatibility; less seamless than a native interface; block entities and block states need correct serialization.

## Architecture D: Agent bot in a live world

A bot connects to a Minecraft server, navigates to a site, and places blocks through game actions. It may inspect the area and adapt construction to obstacles.

**Strengths:** demonstrates embodied planning and can respond to the actual world; useful for survival-style constraints and autonomous behavior.

**Costs:** navigation, reach, scaffolding, inventory, hazards, permissions, and recovery make the task much harder. It is a poor first integration if the main goal is to test building quality.

## Recommended MVP architecture

Build the prompt-to-blueprint and validation pipeline as a standalone service or CLI first, with deterministic rendering to a schematic or test world. Then connect it to a server plugin or mod. This keeps model iteration fast and lets the same generation core support multiple front ends. Keep model-provider calls behind an interface so an API model, local model, or deterministic test double can be substituted.
