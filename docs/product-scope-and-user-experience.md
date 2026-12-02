# Product Scope and User Experience

The functional scope and blueprint contract are defined in [Decision 4](decisions/04-blueprint-and-scope.md). This page clarifies the user-facing promise.

## MVP promise

The user describes an architectural structure, reviews the normalized requirements, previews the plan, and confirms construction. The initial release supports a bounded set of building typologies and reusable components. A text prompt produces an interpretation; it does not guarantee a faithful reconstruction of a specific building.

## Interaction principles

- Explicit dimensions, palette, and required features are hard constraints.
- Apply visible defaults for minor omissions; ask for changes when requirements conflict.
- Before changing the world, show the bounds, block count, and impact on occupied positions.
- Let the user cancel; undo is available only when prior block states were captured.
- Natural-language editing of arbitrary existing structures is outside the MVP.
