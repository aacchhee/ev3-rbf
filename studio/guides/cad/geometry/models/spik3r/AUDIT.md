# SPIK3R · 31313, Mission 5

[Build from loose parts](BUILD.md) · [Model](model.ldr) · [Overview with beacon](overview.png) · [Front](front.png) · [Back](back.png) · [Side](side.png)

## Design and references

LEGO’s [instructions](https://www.lego.com/cdn/product-assets/product.bi.additional.extra.pdf/31313_X_SPIK3R.pdf) show the [complete pair on p. 87](https://www.lego.com/cdn/product-assets/product.bi.additional.extra.pdf/31313_X_SPIK3R.pdf#page=87). Compare the [drive links on p. 59](https://www.lego.com/cdn/product-assets/product.bi.additional.extra.pdf/31313_X_SPIK3R.pdf#page=59), [mount and wiring on p. 62](https://www.lego.com/cdn/product-assets/product.bi.additional.extra.pdf/31313_X_SPIK3R.pdf#page=62) and [finished sensor on pp. 81–82](https://www.lego.com/cdn/product-assets/product.bi.additional.extra.pdf/31313_X_SPIK3R.pdf#page=81). The 89-page PDF is external. Its SHA-256 is `a86149eb8db1ec0bd0f322a23b05348603c36ab78d08f8cb2234ada4a5740436`.

The original LDraw assembly is [Philippe Hurbain (Philo), “Spike3r”](https://library.ldraw.org/omr/sets/1018) ([picture](https://library.ldraw.org/media/omr_models/1215/31313-1_Spike3r.png)). Adaptation, grouping and illustrations by ev3-rbf contributors under [CC BY 2.0](https://creativecommons.org/licenses/by/2.0/), as specified by the model's CCAL header. Retain this attribution. See [LDraw library terms](https://library.ldraw.org/documentation/licenses-and-legal/legal-information). LEGO designed the robot.

The OMR [1215](https://library.ldraw.org/webgl/omr/1215) and [1530](https://library.ldraw.org/webgl/omr/1530) viewer downloads both yield `31313-1_Spike3r.mpd` with SHA-256 `b3137281cd1b7ec69c7dc04b7c47e4909db98c876a00a876835dbc580d356f21`. This digest identifies the base64-decoded **viewer** MPD with embedded parts. [convert.py](convert.py) retains credited placement records only. The [local selection](selection.txt) omits cables and embedded geometry, and substitutes plain panels for the two decorated magazine shortcuts.

[Kuramapicka1's LXF](https://bricksafe.com/files/Kuramapicka1/mindstormev3-standard/31313%20spiker.lxf) is comparison only. No redistribution terms were identified. SHA-256 `55742a59de8302e74d869bc3b93affb8e818d3c1bf90aa6fd50270fb9d4c4a6a`, LXFML 5.0, LDD 4.3, BrickSet 2670. Its 392 bricks (399 part records) include the beacon, three balls and four 25 cm cables. Removing the cables gives the same total of 388 physical items. Part types differ, e.g. this drawing retains two smooth grey pins in the crank links (p. 58), whereas the LXF inventory has two more 2780s. No LXF placements or images were used.

## Changes and checks

- [layout.py](layout.py) flattens placement frames, squares the rounded bases and reuses both middle legs, all four outer legs and both claws as subassemblies. The individual mounting frames preserve the crank phase and opposing claw orientation. The rear motor case and separately angled red hub count as two references for one motor. The file contains 389 placements, including 27 for the freestanding beacon bug.
- The AA cover follows p. 24. The six white panels and 12 associated fasteners and beams on pp. 63–67 are reconstructed from LEGO's diagrams. The upper side holes take pins at positions −80, −40 and 80 LDraw units along the brick. Check [the first inner face](pins-35.png) and [the other inner face](pins-36.png).
- The 7L rear pivot beam carries its pin at its rotated end hole (body row 79). Page 43 calls for four ball pins on four pivot arms. The surplus overlapping ball pin (row 133) is excluded. For [the pose on pp. 44 and 59](links.png), the cranks are one hole up and one hole down. Each outer arm turns about its tan pin until its ball centre is eight holes from its crank ball. The same rotation carries the lower beam, blade, axle and upper arm. This closes a gap of up to 3.12 LDU at the outer sockets in the rounded source placements.
- [Connection checks](checks.py) read the generated model. They pair all twelve link sockets with the centres of the four walking and two claw linkages, check both opposed crank pins, all four red mounting pins, the six fairings, their bridge pins and the tail cover attachments. The centre tolerance is 0.005 hole pitches (0.04 mm). It measures the CAD coordinates only.
- The magazine projects three holes above the launcher and one hole forwards in the launcher's frame. Its feed guide sits at 22.5° to the fork. The two pins on each 5L arm locate its split block. The side ears sit centrally between the prongs, eliminating the 0.13 mm transverse offset of the original pose. The check compares each outer shaft and block with its ear to 0.00001 pitch in the exported coordinates. The centre bore intersects a one-pitch circle about the two fixed elbow pins. Using the nearer intersection locates the short cross axle and sets both 2L links. The 5L shaft ends at the back wall of the grey connector. Successive balls are now spaced at the nominal 16.5 mm along the illustrated feed path, in the centre plane. The calculation uses nominal lengths and a single pose. Confirm the clip lock, side axle insertion depth, ball feeding, fairing clearance and full travel of the links on a real build.
- Four 25 cm cables are specified in the stages and omitted from CAD, along with decorative stickers and battery cells. Tail D, walking motor B, claw motor A, infrared sensor 4. The LEGO sequence shows no touch sensor on input 1. Verify cable slack at the tail and leg pivots. The loaded pose illustrates p. 26. Leave the magazine empty during assembly.
- The offline checks cover finite rigid transforms, duplicate placements, LDraw part resolution and visible changes in each of 45 stages. Some pins are concealed by later parts within a stage. There has been no physical build, wire routing, collision or motion test.

## Outer leg fasteners

[LEGO pp. 56–57, step 28](https://www.lego.com/cdn/product-assets/product.bi.additional.extra.pdf/31313_X_SPIK3R.pdf#page=56) shows four 3L axles inside the leg assemblies and four more at the chassis pivots. Each mounting axle (4519) crosses the red block (42003) and the second hole from the straight end of both leg beams (32271). Both beams touch the faces of the block. The generator seats each complete leg against that bore and keeps the four link-bar supports in their original positions. The rear leg bores were about 7 LDU off that line before seating.

[LEGO pp. 47 and 51](https://www.lego.com/cdn/product-assets/product.bi.additional.extra.pdf/31313_X_SPIK3R.pdf#page=47) and p. 56 show blue axle pins (43093) through six grey connector eyes (87082). The strict geometry checker treats the eye as part of a solid stem axis. The six listed exceptions cover those individual crossings. The per-model check measures the bore and pin axes in every instance.

The [kit inventory, p. 47](https://www.lego.com/cdn/product-assets/product.bi.core.pdf/6124045.pdf#page=47) supplies six black ball pins (4184169) and 22 grey 3L axles (4211815). This model uses all six and all 22. The four red 11L beams (4562805) remain available for other models. The [Quarto manual](spik3r.qmd) has a four-language selector and links to each stage.

## Offline reproduction

From this folder, with Python 3.11+ and Node.js 22.15+ available, use the local official `build/ldraw-library.zip` at the repository root (SHA-256 `5aa29ab0e89f8956922eb3ccee8bdc98b99c1b51f2766ca3419315b9ad210241`).

```sh
python -B build.py
python -B build.py --render
quarto render spik3r.qmd
```

The first command rebuilds the LDraw model, [four-language chapters](assemblies.yml) and manual from the selected records and [stage text](instructions.txt). The second also recreates the pictures. To verify the source selection independently, run `python -B convert.py /path/to/1215.json` against a saved viewer response before the commands above. No other source downloads are needed.
