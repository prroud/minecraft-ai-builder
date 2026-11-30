# Decision 1: Platform and Minecraft Version

**Status:** Proposed baseline for the MVP  
**Decision:** Minecraft: Java Edition 26.3, using Fabric.

## Why this baseline

The project is explicitly an in-game mod, so Java Edition is the direct target for the established mod ecosystem. Fabric has published support for Minecraft 26.3 and provides a version-matched example mod template. Minecraft Java 26.3 is a released version, not a pre-release, as of this decision (30 November 2026). Its release includes additional building palette options such as poplar wood, wool stairs and slabs, and concrete stairs and slabs. [Minecraft Java 26.3 release notes](https://www.minecraft.net/en-us/article/minecraft-java-edition-26-3), [Fabric for Minecraft 26.3](https://fabricmc.net/2026/09/15/263.html), [Fabric example mod, 26.3 branch](https://github.com/FabricMC/fabric-example-mod/tree/26.3)

This is a practical starting point, not a promise that the mod will support every release or snapshot. More blocks help with palette and detail, but do not by themselves improve architectural planning or structural coherence.

## Compatibility boundary

- Target **Java Edition 26.3 stable** for the first implementation.
- Use the Fabric Loader, Fabric API, mappings, and Java toolchain versions specified by the 26.3 Fabric template at implementation time.
- Do not target snapshots, pre-releases, Bedrock, or multiple Minecraft versions in the MVP.
- Recheck the Fabric and dependency compatibility matrix before making a release; mod support can lag behind a game release.
- Keep model planning and blueprint data independent of Minecraft classes where practical. This makes later version ports easier, but does not make them automatic.

## Why not target “the newest version” dynamically

Minecraft updates can change APIs, block registries, serialization, and mod-loader compatibility. Supporting whichever version happens to be newest would turn version maintenance into part of every feature. A pinned stable target gives reproducible development and testing. Revisit the target if 26.3 proves incompatible with a required library or if a later stable release is available and its mod ecosystem is ready.

## Release metadata to record

Every build should report its Minecraft version, Fabric Loader/API versions, mod version, and blueprint schema version. Fail clearly when a blueprint references unavailable blocks rather than silently substituting unrelated materials.
