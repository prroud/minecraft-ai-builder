# Platform, World, and Execution

Detailed platform, execution, and safety choices are in [Decision 1](decisions/01-platform-and-version.md), [Decision 2](decisions/02-mod-architecture.md), and [Decision 3](decisions/03-incremental-building.md). This page summarizes their operational consequences.

## Execution contract

- Target Java Edition and Fabric on one pinned version for the in-game MVP.
- First prototype: an independent generator that exports a structure without editing a live world.
- In-game integration: the server is authoritative, and the user previews and confirms construction.
- Enforce limits for dimensions, height, block count, allowed blocks, and batch size.
- Never silently destroy occupied blocks. Replacing them requires an explicit option and undo support.
- Long-running jobs report progress, support pause/cancel, and expose failures clearly.

Survival bots, resource gathering, terrain adaptation, and multiple platforms are outside the initial scope.
