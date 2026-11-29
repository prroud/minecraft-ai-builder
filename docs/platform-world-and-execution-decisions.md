# Platform, World, and Execution Decisions

This document covers choices that determine how a generated structure reaches a Minecraft world and what limits must be enforced while doing so.

## 1. Pick the edition, version, and execution environment

Choose the target edition (Java or Bedrock), Minecraft version, and supported server/mod platform before committing to an integration design. Block identifiers, states, APIs, and structure formats vary. “Supports Minecraft” is too broad for a first release; publish a specific compatibility target and test against it.

For an MVP, Java Edition with a server plugin or an external schematic workflow is a practical route. A client mod is appropriate when in-game interaction is central. Bedrock support should be treated as a separate integration effort rather than assumed to follow automatically from Java support.

## 2. Choose how the structure is applied

### Direct server placement

The server plugin writes block states into the world. This offers the smoothest user flow and lets the server enforce permissions and protected regions. The implementation must avoid blocking the game tick, place blocks in bounded batches, handle partial failures, and support cancellation.

### Schematic export and import

The generator exports a structure file that the user imports with a compatible tool. This makes the AI pipeline independently testable and avoids needing a full in-game interface early. It adds an import step and requires format/version testing, especially for block states, block entities, and origin semantics.

### Client mod placement

A mod can provide prompts and previews, but multiplayer edits need server-side authorization. The client should not be treated as the authority for changing a shared world.

### Live player bot

A bot builds through normal in-game actions. This is valuable when navigation, resource gathering, scaffolding, and embodied behavior are part of the goal. It adds substantial complexity around movement, reach, inventory, hazards, and server rules. Choose it only if those behaviors are part of the project’s central claim.

**Recommended progression:** first export and inspect a schematic or place structures in a disposable development world; then add a server plugin or mod interface. Add a bot only if autonomous construction is a deliberate later milestone.

## 3. Decide whether terrain matters

There are three useful levels:

1. **Flat placement:** place on a flat cleared platform. Simplest and best for an initial geometry prototype.
2. **Basic terrain adaptation:** sample ground height, find a suitable footprint, and use foundations or limited leveling.
3. **World-aware placement:** reason about trees, water, paths, existing structures, claims, and nearby buildings.

Terrain adaptation affects the plan itself. Decide whether the building should preserve the landscape, modify it, or refuse placement when the site is unsuitable. Do not let the generator silently clear large areas.

## 4. Decide whether construction is instant or physical

Instant placement is the simplest way to validate structure quality. Block-by-block construction can be more immersive, but introduces order dependencies, inventory and survival constraints, scaffolding, and interruption recovery. Keep the generated blueprint independent of execution mode so the same plan can later be pasted instantly or executed by an agent.

## 5. Establish resource and region limits

Every job should have explicit caps before planning and again before placement:

- maximum width, depth, height, and total block count;
- maximum model calls and retries;
- maximum generation and placement time;
- maximum number of blocks changed outside the requested footprint;
- allowed block palette and handling of unknown block IDs.

In multiplayer, check player permissions, server operator policies, claims, and protected regions. Require confirmation before destructive replacement of existing blocks. A preview should show the affected bounding box and estimated changes.

## 6. Plan for cancellation, partial failure, and undo

Large placements can be interrupted by server restart, disconnect, or an exception. Assign each placement a job ID and track progress. Define whether cancellation stops immediately or after the current batch. If the system can record previous block states, expose an undo operation with clear retention limits. Otherwise, state that undo is unavailable before confirmation.

Retries must not duplicate a structure. Placement should either be idempotent for the same job and location or detect that a previous attempt partially completed.

## 7. Protect secrets and world data

Do not package a model-provider secret inside a distributed client mod. Keep credentials on a backend or use a deliberate bring-your-own-key design. Send only the prompt and world context required for generation. Screenshots, player identity, and world data should not be uploaded by default; disclose and minimize any collection that is necessary.

## Recommended initial operational contract

- State exact edition, version, and platform compatibility.
- Place only inside a confirmed bounding box in a disposable or authorized world.
- Enforce dimensions, block count, palette, and permission checks in code.
- Run model/network calls off the game tick thread.
- Apply large edits in batches with progress and cancellation.
- Make partial completion visible and document whether undo is supported.
