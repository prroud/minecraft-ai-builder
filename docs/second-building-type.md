# Second building type — transcription draft

The second type has now been implemented in `blueprint.py` and `compiler.py`. The schema also supports optional cabin levels, room dividers, and flat or gable roofs.

## Proposed distinction

- `cabin` is the current enclosed building. The old JSON remains valid because a missing `type` defaults to `cabin`.
- `pavilion` has an open floor plan: a floor, four corner posts, and a flat roof. It does not require walls, doors, or windows.

## Generate the new structure

From the repository root, run:

```powershell
python -m mc_builder examples/open-pavilion.json --output build/open-pavilion.nbt
```

To load it in Java 26.3, copy it to `<world>/generated/minecraft/structure/open-pavilion.nbt` and use `minecraft:open-pavilion` in a structure block, or run `/place template minecraft:open-pavilion` in a safe area.

Run the [geometry benchmark](benchmark.md) to check both types across multiple sizes, materials, and the extended cabin features. The user has confirmed that `build/pavilion.nbt` and `build/open-pavilion.nbt` load correctly in-game. A prompt/blueprint benchmark can follow after a planner is introduced.
