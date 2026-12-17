# Decocraft Depth Fix

An unofficial, Codex-assisted Fabric compatibility patch for Decocraft 4.0.4 on Minecraft 26.3.

## What it fixes

With Decocraft's physically based rendering (PBR) enabled, the client can crash during the 3D HUD depth pass with `Render pass color attachment count must match pipeline color target state count.` Decocraft's pipeline builder adds five color targets to `minecraft:pipeline/integrate_depth`. Minecraft still creates that pass with zero color attachments because it writes depth only.

One client-side Mixin restores zero color targets for that specific pipeline before RenderPearl reads the target count. The HUD depth draw still runs, and other pipelines use their existing configuration. The patch has no block registrations, assets, or save-data hooks. [Minecraft 26.3 release notes](https://www.minecraft.net/en-us/article/minecraft-java-edition-26-3)

## Install

1. Download `decocraft-depth-fix-1.0.0.jar` from the [v1.0.0 release](../../releases/tag/v1.0.0).
2. Place the JAR in the client profile's `mods` folder alongside Decocraft 4.0.4.
3. Launch Minecraft 26.3 with Fabric. To roll back, remove the companion JAR.

The release JAR has SHA-256 `dd47b33dd2767437d4d298f046276de04bce2a4ff12b7ed25f8a6f9ff9a1c705`.

## Compatibility and verification

- The mod targets Minecraft 26.3, Decocraft 4.0.4, Java 25, and Fabric Loader 0.18.2 or newer. The test used Fabric Loader 0.20.1, OpenGL, Sodium 0.9.2, Iris 1.11.7 with its shader pack off, and Decocraft PBR enabled.
- An unpatched world backup reproduced the crash at two chunks of render distance. With the patch, the same backup completed six test stops and 440 HUD depth passes, including two returns to the reported crash location, then saved normally. Comparing all original Overworld chunks found zero changes to Decocraft block states or block entity data.
- The separate sink collision crash in Decocraft 4.0.3 is covered by Decocraft's own 4.0.4 fix. Both affected sinks and their fillers passed client and integrated-server collision checks with 4.0.4 installed. [Decocraft 4.0.4 release](https://modrinth.com/mod/decocraft/version/NnSrhBf2)
- Vulkan and active Iris shader packs are outside the verified configuration. The patch does not change Sodium terrain emissive rendering.

## Build from source

Use Python 3.9 or later and a Java 25 JDK. Supply the Minecraft 26.3 client JAR, Fabric's Sponge Mixin JAR, and the ASM core JAR from your local installation. The tested toolchain used Sponge Mixin `0.17.5+mixin.0.8.7` and ASM `9.10.1`. The build reads those dependencies locally and packages only the patch and its metadata.

```text
python build.py --minecraft path/to/client.jar --mixin path/to/sponge-mixin.jar --asm path/to/asm.jar
```

Use `--javac` to select the Java 25 compiler if needed. The output is `build/decocraft-depth-fix-1.0.0.jar`. The release asset is the exact backup-tested JAR. A local rebuild can have a different archive hash due to packaging metadata or compiler differences.

## Credits and license

Decocraft is by RazzleberryFox, Momoko, Professor Mobius, and taelnia. This independent project is unaffiliated with the Decocraft team. The [MIT license](LICENSE) applies to the original patch code. Decocraft is separately licensed. [Decocraft project](https://www.curseforge.com/minecraft/mc-mods/decocraft)
