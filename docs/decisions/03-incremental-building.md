# Decision 3: Block-by-Block Construction

**Status:** Proposed MVP behavior  
**Decision:** Build from a validated placement queue in small batches, with configurable pacing and player controls. The initial MVP uses server-authoritative placement rather than a walking bot.

## Meaning of “block by block”

For the MVP, “block by block” means that blocks are applied incrementally over game ticks so the construction is visible and can be paused or cancelled. It does **not** mean that a simulated player mines, walks, crafts, or consumes inventory. That would require a separate agent/inventory system and is deliberately deferred.

Offer at least two pacing presets if implementation permits: **fast** (larger bounded batches) and **showcase** (slower visible construction). Keep the block rate configurable rather than hardcoding a value before profiling. Enforce a maximum batch size and maximum total placements per job.

## Placement ordering

The compiler should create an explicit order rather than iterating arbitrary map order. A useful default is:

1. foundations and structural supports;
2. floors and major walls;
3. upper floors and roof structure;
4. windows, doors, stairs, and orientation-sensitive blocks;
5. interior details and decoration.

The ordering is a dependency aid, not a physics simulation. Each placement should include the final block state and, where needed, orientation derived from the blueprint. Test paired blocks (doors, beds, tall plants), gravity-affected blocks, fluids, redstone, and block entities explicitly; some require special handling or should be excluded initially.

## Safety and world impact

Before confirmation, show the bounding box, expected block count, and whether existing non-air blocks will be replaced. The default should be to **reject or skip occupied positions**, not destroy existing builds silently. Provide explicit replace behavior only as a separate user option with a clear warning and undo support.

Check build height, loaded chunks, permissions, protected regions where integration allows, and configured volume limits. Avoid loading arbitrary distant chunks just to complete a placement. If the player leaves the area or chunks unload, pause or fail with a clear status.

## Job lifecycle

Each build is a job with an ID and states such as `PLANNING`, `READY_FOR_REVIEW`, `BUILDING`, `PAUSED`, `CANCELLED`, `COMPLETED`, and `FAILED`. Placement should be idempotent for a job/position where possible. A server restart or exception must not leave an invisible job that resumes unexpectedly.

Pause stops after the current safe batch. Cancel stops further placements and reports how many blocks were placed. Define whether cancelling can roll back; do not imply rollback if the prior block states were not captured.

## Undo strategy

If undo is included, capture the original block state for every changed position before placement. Store the record in a bounded, world-local format with a configurable size/retention cap. Undo should only revert positions that still match the block state placed by this job; if another player has since changed a block, skip it and report the conflict. This avoids overwriting later player work.

## Survival mode decision

The first version should target creative/operator-authorized use and should not pretend to implement survival construction. A later survival mode would need an explicit block inventory plan, material availability checks, acquisition/crafting, placement reach, and recovery behavior. Those requirements are independent of the blueprint generator.

## Performance acceptance

Profile small and near-limit builds in a disposable world. Track placements per tick, server tick time, total duration, chunk transitions, cancellation latency, and memory for undo data. Choose default pacing from observed performance on a reference machine rather than intuition.
