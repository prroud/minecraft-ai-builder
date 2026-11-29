# Product Scope and User Experience Decisions

This document turns the main product questions into explicit choices. The goal is to select a small first release that can be evaluated before expanding into a general-purpose Minecraft architect.

## 1. Define what “build from a prompt” means

A prompt such as “build Walter White's house” can mean several different things:

1. **Style-inspired design:** create an original house with recognizable high-level traits (for example, a modest suburban single-story home).
2. **Reference-based recreation:** use one or more supplied screenshots, maps, or plans and approximate their visible features.
3. **Faithful reconstruction:** reproduce a particular building as accurately as possible, including proportions and details.

These are different product promises. Style-inspired generation is the most practical first target. Reference-based work requires an image or plan input path and a way to translate visual evidence into geometry. Faithful reconstruction requires suitable source material, scale and camera reasoning, and a much stronger evaluation process. The UI should label generated output as an interpretation unless it has been checked against a specific reference.

## 2. Choose the initial building domain

Possible scopes include houses, towers, shops, interiors, complete settlements, or arbitrary structures. A narrow domain makes it possible to implement and evaluate useful building rules. A house-focused MVP can support a few roof types, floor plans, facades, doors, windows, and optional rooms. A settlement generator adds roads, terrain adaptation, relationships between buildings, and larger world edits.

**Recommended first scope:** one building category, such as small houses, with a bounded footprint and a modest block palette. Support a few meaningful choices—number of floors, style, materials, and required rooms—rather than claiming arbitrary architecture.

## 3. Decide which constraints are hard

Separate requirements into two groups:

- **Hard constraints:** dimensions, maximum volume, required features, allowed block palette, placement region, and world-height bounds. These must be validated in code.
- **Soft preferences:** “cozy,” “modern,” “in the style of,” color balance, or visual complexity. These guide the planner and may need human judgment.

When constraints conflict, define predictable behavior. For example, if the requested room list cannot fit inside the requested footprint, the system should ask the user to enlarge the footprint or remove a room rather than silently violate one requirement.

## 4. Decide how much control to give the user

The user experience can range from one-shot generation to iterative editing:

- **One-shot:** prompt and place. Fastest to build, but errors are costly and frustrating.
- **Preview then place:** inspect the footprint, palette, and structure before changing the world. This is a strong default for any shared world.
- **Editable plan:** let the user adjust dimensions, room positions, or materials before placement. More useful but requires a good plan editor.
- **Iterative refinement:** allow follow-up requests such as “make the roof steeper.” This needs versioned plans and a clear strategy for changing existing blocks safely.

**Recommended first interaction:** generate a plan, show a schematic or ghost preview and a concise summary, then ask the user to confirm placement. Include regenerate, rotate, cancel, and (where possible) undo actions. Avoid building an elaborate visual editor until people have tried the basic loop.

## 5. Decide when the user should clarify

Prompts can be missing important details or contain contradictions. Establish defaults for optional settings and ask a short clarification only when an ambiguity changes the build materially. Examples include conflicting dimensions, an impossible room list, or “use only stone” combined with a requirement for wooden doors if the palette is strict.

Store the normalized request alongside the original prompt during a job so that the user can see what the system understood. Do not hide assumptions such as the chosen orientation or interpretation of a fictional reference.

## 6. Define a useful MVP success criterion

Before expanding scope, define an acceptance target that can be checked. For example: on a fixed set of house prompts, the system produces a valid bounded plan, respects all hard constraints, exports or places the structure, and lets the user preview it before placement. Human reviewers can separately rate coherence and prompt adherence.

Do not use a single attractive demo as the only success measure. Include simple prompts, unusual constraints, underspecified prompts, and at least a few failures in the evaluation set.

## Recommended product decisions for the first release

- Describe output as an AI-generated interpretation, not an exact replica.
- Support one category and a bounded maximum size.
- Treat dimensions, palette allowlists, and required features as hard constraints.
- Use defaults for minor omissions and ask about consequential conflicts.
- Preview before world modification; support cancellation and aim for undo.
- Add additional building categories only after benchmark results identify the next useful step.
