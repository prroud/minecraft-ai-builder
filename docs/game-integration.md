# Minecraft Integration

The target platform and component boundaries are defined in [Decision 1](decisions/01-platform-and-version.md) and [Decision 2](decisions/02-mod-architecture.md). The first export milestone is in [next-steps.md](next-steps.md).

## Prototype stage

The compiler exports a structure to an agreed format for inspection in a test world. Verify dimensions, orientation, block states, and origin semantics. Record the format version and import tool because this is a compatibility boundary.

## Fabric stage

The mod captures the prompt, shows a preview, and reports job status. The server performs authorized world changes; model calls must not block game ticks. Placement runs in bounded batches with cancellation and optional undo.

Do not embed provider keys in a distributed client. By default, send only the prompt and planning options required; do not send world snapshots or player identity.
