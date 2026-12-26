# Photo quality audit

## Original photographs

Use the one-based PDF page, including the cover, as the file number in [quality.csv](quality.csv). Each of the **779** entries marked `soft edges` has exactly one raster image in the source PDF. All corresponding WebPs are 1600 × 1200. Counts and native image sizes come from the PDF image objects before page rendering.

| Original instructions | Flagged pages | Embedded pixels |
|---|---:|---|
| [DroidBot 2 · XCode Monks, design by Sanjay and Arvind Seshan](https://ev3lessons.com/RobotDesigns/instructions/droidbot2instructions.pdf) | 127 | 512 × 384 except page 34 at 288 × 384 |
| [NXT Rov3r · Ahmad Sahar](https://ev3lessons.com/RobotDesigns/instructions/NXTRov3r.pdf) | 108 | 512 × 382 |
| [Driving Bas3 · Ahmad Sahar](https://ev3lessons.com/RobotDesigns/instructions/DrivingBas3.pdf) | 131 | 512 × 382 |
| [East3r Bunny · Ahmad Sahar](https://ev3lessons.com/RobotDesigns/instructions/EAST3RBUNNY.pdf) | 131 | 512 × 382 |
| [Roost3r · Ahmad Sahar](https://ev3lessons.com/RobotDesigns/instructions/ROOST3R.pdf) | 186 | 512 × 382 |
| [Wytch3 · Ahmad Sahar](https://ev3lessons.com/RobotDesigns/instructions/wytch3.pdf) | 96 | 512 × 382 |

A page-wide photo is enlarged about 3.1 times in each direction. This spreads a sharp edge across several pixels. Blank backgrounds, dark-on-dark joints and white pieces on a pale floor also reduce the proportion of strong edges. Rendering the same PDF at higher resolution cannot recover hidden pin holes. Preserve the page and any overlaid labels. Where a standalone crop is needed, extract the original JPEG directly to avoid a second lossy encoding.

## Visual checks

Compared contact sheets and enlarged individual source photographs. To select close-ups, ranked the original grayscale photographs within each manual by the ratio of squared one-pixel to four-pixel differences, summed horizontally and vertically. This favours images with few fine edges. The resolution check covers every flagged page. The focus assessment is a sample.

* **Blur on the main subject** is clearest on [Wytch3 80](wytch3/80.webp). Both small red links and blue pins lose edge detail. The [redrawn joint](../cad-drive/wytch3-80.png) uses evidence from both neighbouring pictures. Check the loose parts on [79](wytch3/79.webp) and their mounted orientation on [81](wytch3/81.webp).
* **Local focus loss** affects the near cable on [DroidBot 2 27](droidbot-2/27.webp), the periphery of the red bracket on 76 and the far socket on 85. The central rails and pins remain distinguishable. On [NXT Rov3r 93](nxt-rov3r/93.webp) the loose plug is soft while the sockets remain legible. Check 94. The left foreground on 85 is out of focus. On [Driving Bas3 124](driving-bas3/124.webp) the protruding axle tip is soft. Compare 126. Pages 110, 112–114 and 116 have milder focus falloff near the camera.
* **Obstruction or low light** affects DroidBot 2 38 (cables across ports), NXT Rov3r 99 (hand) and Driving Bas3 131 (dark mechanism behind a cable). Sharpening cannot expose these connections.

Keep all photographic steps. The [EV3Lessons catalogue](https://ev3lessons.com/en/RobotDesigns.html) offers a [completed DroidBot 2 LXF](https://ev3lessons.com/RobotDesigns/instructions/droidbot2.lxf) without wiring or saved steps. Use the [new CAD overview](../cad-drive/droidbot-2.png) alongside page 138. For Driving Bas3 and NXT Rov3r the catalogue links the PDFs. No higher-resolution construction photos or matching CAD were identified there. Better detail requires original camera files or new photos of the same verified assemblies.

## Page decisions

Ranges are inclusive. Keep all pages in `pages`. Entries outside the review lists have a measured size limit and no individual focus verdict. `clearSubject` marks sampled pages with discernible central details despite the edge score. `local` and `blur` distinguish local focus falloff from blur across the subject. `obscured` flags visibility problems. The keys match the image directories.

```json
{
  "droidbot-2": {"pages":[[2,4],[11,14],[18,29],[31,138]],"local":[27,76,85],"obscured":[38],"clearSubject":[3,11,12,13,18,24,40,77,79,83,131,132]},
  "nxt-rov3r": {"pages":[[2,109]],"local":[85,93],"obscured":[99],"clearSubject":[5,77,81,83,87,89,94,100,106]},
  "driving-bas3": {"pages":[[2,132]],"local":[110,112,113,114,116,124],"obscured":[131],"clearSubject":[13,15,16,107,126]},
  "east3r-bunny": {"pages":[[2,132]],"clearSubject":[22,35,36,37,102,103,107,114]},
  "roost3r": {"pages":[[2,187]],"clearSubject":[23,25,52,80,120,123,126,127]},
  "wytch3": {"pages":[[2,97]],"blur":[80],"clearSubject":[38,65,68,70,73,76,77,78,79,81,82,83,84]}
}
```
