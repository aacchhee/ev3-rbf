# Offset-neck desert walker

Inspired by [FLLCasts material 416](https://www.fllcasts.com/materials/416-camel-built-from-lego-ev3-mindstorms). An independent opposing motor layout with a laterally offset neck and four paired rod assemblies. Four separate horizontal rims carry pairs of rods. The proposal uses a 24:8:24 train per leg. Adjacent large gears have the same ideal angular velocity, so equal eccentric vectors keep each 5L link parallel to the rail. The diagonal phase is a hypothesis. Two leg heights are 20 LDU apart. Use the single-centre axle-hole gear with four round eccentric holes. Each rim is captive between two grey bushes and two half bushes. Check the neck brace, drive synchronisation and cable route before applying load. Three leads are omitted. No gait or load test.

## Rebuild

From the directory above this one, use Python 3.11+, NumPy and Node 22.15+. SCRATCH must contain the pinned `ldraw-library.zip` from [prepare.py](../../../prepare.py).

```sh
python -B fll-416/assemble.py SCRATCH
python -B ../check.py SCRATCH/ldraw-library.zip fll-416/model.ldr
python -B check_fieldguide.py --replay SCRATCH fll-416
```

[Assembly](BUILD.md) · [Loose parts](parts.md) · [LDraw credits and notices](credits.json) · [LEGO Education surveys](https://education.lego.com/en-gb/product-resources/mindstorms-ev3/downloads/whats-in-the-box/). Compare against one 45544 and one 45560. Cables, batteries and stickers are outside the rigid count. The digital pose has no physical test.

## Illustrated guide

Open [guide.qmd](guide.qmd) with Quarto or read [the illustrated sequence](BUILD.md). See the [kit comparison](kit.md) for counts and additional parts. From the parent directory run `python -B wildlife.py fll-416` after rebuilding the plates. Preview with `quarto preview fll-416/guide.qmd`.
