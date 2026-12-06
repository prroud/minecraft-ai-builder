# Python prototype

The first vertical slice is a standalone Python program. It reads a hand-authored JSON blueprint, validates its dimensions and materials, compiles a deterministic cabin-like pavilion, and writes a gzip-compressed Java structure NBT file. It has no Minecraft, model, or third-party Python dependency.

## Generate the example

From the repository root:

```powershell
python -m mc_builder examples/pavilion.json --output build/pavilion.nbt
```

The planner contract is frozen at [blueprint schema v2](../schemas/blueprint-v2.schema.json): coordinates start at `(0, 0, 0)`, dimensions are X/Y/Z, Y=0 is the floor, the door is on the north (Z=0) face, and windows are centered on the two side walls. The prototype currently supports a deliberately small list of vanilla materials and structures from 5×4×5 through 32×24×32 blocks, capped at 16,384 volume. Version 1 is rejected so training examples cannot mix different contracts.

Optional blueprint fields include `levels` (1–4, cabins only), `room_dividers` (interior X coordinates, cabins only), and `roof_shape` (`flat` or stepped `gable`). See `examples/cabin-gabled.json` for a combined example.

## Load in a Java world

Copy the output to the target world's generated structure directory:

```text
.minecraft/saves/<world>/generated/minecraft/structure/pavilion.nbt
```

In a creative world with cheats enabled, give yourself a structure block (`/give @s minecraft:structure_block`), place it, choose **Load**, enter `minecraft:pavilion`, then press **Load**. The structure origin corresponds to the structure block's position. Use a disposable world for the first inspection.

The exporter currently targets Minecraft Java 26.3's data version 5023 and its lowercase block-state palette fields (`id` and `properties`). Recheck these details if the selected Minecraft version changes.

## Current limits

This is a geometry and export prototype, not a mod or AI planner. The current schema supports flat or stepped gable roofs, up to four levels, and optional interior room dividers for cabins. Windows are full glass blocks and the material palette is allowlisted in code. The user has confirmed that both `build/pavilion.nbt` and `build/open-pavilion.nbt` load correctly in a Minecraft world; the exact game version and visual review details were not recorded. The [geometry benchmark](benchmark.md) covers the compiler and invalid blueprint regression cases.
