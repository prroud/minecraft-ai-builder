# Decision 4: MVP Scope and Blueprint Contract

**Status:** Proposed MVP contract  
**Decision:** Start with small residential buildings and let an LLM produce a high-level, versioned blueprint; deterministic code expands it into blocks.

## MVP building scope

Support a small house with a bounded footprint, one or two floors, a configurable palette, a small set of roof types, doors/windows, and a few optional rooms. The first release should optimize for coherent geometry and reliable construction, not unrestricted architecture or exact replicas of fictional homes.

When a prompt names a real or fictional building, describe the result as an **interpretation** unless the user supplies a reference and the system has an explicit reconstruction workflow. Do not promise exact likeness from text alone.

## Input options

The prompt is accompanied by explicit values where possible:

- maximum width, depth, and height;
- building category and style tags;
- allowed block palette or preferred materials;
- required features (for example, two floors or a bedroom);
- whether an interior is requested;
- placement behavior for occupied blocks.

The UI should expose defaults and show the normalized request so users can catch incorrect assumptions before generation.

## Blueprint responsibilities

The LLM returns architectural intent, not arbitrary executable code and not a giant one-token-per-block list. A versioned blueprint may contain:

- requested bounding dimensions and orientation;
- palette choices resolved to valid namespaced block IDs;
- floor rectangles and room relationships;
- wall/facade, opening, roof, and decoration components;
- required features and notes about soft style preferences.

The deterministic compiler derives exact coordinates and block states. It owns rotations, block-state construction, paired blocks, bounds, placement ordering, and material fallback policy.

## Hard constraints versus preferences

Hard constraints include maximum volume, dimensions, allowed blocks, required features, world height, and placement permissions. Validate these in code and fail clearly if they cannot be met. Soft preferences include words such as “cozy,” “modern,” or “inspired by.” They guide style selection and are evaluated with human review.

If the room plan cannot fit the requested footprint, ask the user to enlarge the building or relax a requirement. Do not silently violate hard constraints.

## Blueprint validation

Reject unknown schema versions, invalid coordinates, unsupported blocks, impossible dimensions, overlaps that violate the layout rules, and plans exceeding resource limits. Repairs should be deterministic and limited to documented cases. Keep the original model response and repaired blueprint available in diagnostic logs only when the privacy policy permits it.

## Suggested initial limits

Pick conservative bounds before coding and make them configuration values, for example a maximum footprint around 32 by 32 blocks, a maximum height around 24 blocks, and a strict total placement cap. These are starting hypotheses to validate with performance profiling, not permanent product promises. Include a way to lower limits on slower servers.

## Iteration behavior

For the MVP, regenerate the whole plan when the user asks for a substantial change before placement. After construction, do not attempt natural-language patching of arbitrary existing blocks until there is a reliable mapping from plan components to world positions. Keep the job blueprint so later editing can be added with provenance.
