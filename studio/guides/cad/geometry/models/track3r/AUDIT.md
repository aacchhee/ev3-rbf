# TRACK3R with spinner

Start with [LEGO’s 31313 TRACK3R manual](https://www.lego.com/cdn/product-assets/product.bi.additional.extra.pdf/31313_X_TRACK3R.pdf). Inspect the rotor build, including each white blade and the sensor behind the EV3. Then open [Philippe Hurbain’s entry with the original model picture](https://library.ldraw.org/omr/sets/1018). The OMR lists several files. This reconstruction uses the first TRACK3R MPD.

[Review the build from loose parts](BUILD.md) · [Inspect the complete pose](track3r-reference.png) · [Open the model](model.ldr)

## What changed

The source file `31313 - Mindstorms EV3 - Track3r.mpd` has SHA-256 `2f459ca6b33ae17dd8fe01ebb729532ca96706f4c53e6748047957bbb1dffb30`. [The converter](../tracked-base/convert.py) checks the digest. It flattens the placement hierarchy into a common [chassis](../tracked-base/chassis.ldr) and [spinner and panels](spinner.ldr), centres the coordinate system and omits cables, handset and decorative stickers. The 28 groups are our own build order. Each of the two rubber belts uses 12 curved and 24 straight LDraw segments. Each belt counts as one piece in the guide.

The [assembler](assemble.py) embeds the first 23 stages and appends five stages for this variant. All 234 placements use ordinary library references. Compare how the rails face, the two track loops, both red pivot pins and the rotor attachment. Refer to the LEGO manual for wiring. No motion, interference, part inventory or hardware test has been performed. The hammer, claw and launcher require their own attachment sequences.

Original LDraw model by Philippe Hurbain [Philo]. Adapted and illustrated by ev3-rbf contributors under [CC BY 2.0](https://creativecommons.org/licenses/by/2.0/). See [library terms](https://library.ldraw.org/documentation/licenses-and-legal/legal-information). The original LEGO manual is an external reference.
