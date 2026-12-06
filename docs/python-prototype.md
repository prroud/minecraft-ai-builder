# Python prototype

The first vertical slice is a standalone Python program. It reads a hand-authored JSON blueprint, validates its dimensions and materials, compiles a deterministic cabin-like pavilion, and writes a gzip-compressed Java structure NBT file. It has no Minecraft, model, or third-party Python dependency.

## Generate the example

From the repository root:

```powershell
python -m mc_builder examples/pavilion.json --output build/pavilion.nbt
```

The blueprint is the project's first concrete contract: coordinates start at `(0, 0, 0)`, dimensions are X/Y/Z, Y=0 is the floor, the door is on the north (Z=0) face, windows are centered on the two side walls, and the roof is a flat cap. The prototype currently supports a deliberately small list of vanilla materials and structures from 5×4×5 through 32×24×32 blocks, capped at 16,384 volume.

## Load in a Java world

Copy the output to the target world's generated structure directory:

```text
.minecraft/saves/<world>/generated/minecraft/structure/pavilion.nbt
```

In a creative world with cheats enabled, give yourself a structure block (`/give @s minecraft:structure_block`), place it, choose **Load**, enter `minecraft:pavilion`, then press **Load**. The structure origin corresponds to the structure block's position. Use a disposable world for the first inspection.

The exporter currently targets Minecraft Java 26.3's data version 5023 and its lowercase block-state palette fields (`id` and `properties`). Recheck these details if the selected Minecraft version changes.

## Current limits

This is a geometry and export prototype, not a mod or AI planner. The roof is flat, windows are full glass blocks, the material palette is allowlisted in code, and the output has not yet been visually inspected in-game. The next useful iteration is to load the file in a test world, note geometry or compatibility issues, and then expand the blueprint schema from observed needs.
