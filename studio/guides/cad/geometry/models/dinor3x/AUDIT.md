# DINOR3X · reconstruction notes

Lasse S. Lauesen is credited on the [LEGO MINDSTORMS EV3 Home 31313 cover](https://www.lego.com/cdn/product-assets/product.bi.additional.extra.pdf/31313_X_DINOREX.pdf). The filename spells the robot DINOREX. This reconstruction uses that 125-page edition dated 23 October 2013. See [BUILD.md](BUILD.md) for its SHA-256 digest and source page links. PDF page 1 is the cover and page 125 is the final illustration, printed step 61. The page index is continuous across the separately numbered modules.

[assemble.py](assemble.py) describes the placements in stud pitches. The two large motor hubs lie on X, the head faces +Z and +Y points down. Separate modules are shown at their own scale before they join the main frame. To rebuild, follow [the offline recipe](../BONUS.md) with `dinor3x`. See [PARTS.md](PARTS.md) for part credits and terms. The illustrated stages are independent renderings. No assembled CAD was imported.

## Observations and checks

| PDF pages | What is visible | Inference and how to check it |
| --- | --- | --- |
| 2–8 | Upward switch between two nine-hole uprights. Grey split tip on a seven-hole rocker. Two inward-facing motor cranks. | Pivot depth and switch preload estimated. Hold the motors together before pinning them and confirm the rocker can touch and release the switch. |
| 9–14 | Rear frame across the motor sockets. T pieces and a 15-hole side rail. | Hidden pin directions inferred from the later top view on page 29. Try the upper rails before pressing the pins home. |
| 15–29 | Two open 11 × 5 frames enclose a pair of pulleys. Red blocks fold up to receive the second frame. | The plates show the closed pose even during preassembly. Seat the 8L shafts and holders before folding the blocks. Check for interference at the centre pin and pulley stack and confirm the front mounting holes stay open. |
| 30–65 | Crossed rockers, alternating grey and tan pivots, front knee covers and four long ball links. | Both outer cranks are down as on pages 27–31. This assembly phase differs from the walking pose on the cover. The two side mechanisms use one mirrored construction with separate front and rear feet. Check the order of the spacers and the pin depths on pages 31, 38, 45 and 49. Turn each side by hand with the feet lifted and look for contact at the crossing and the white guards. |
| 66–73 | Tail frame and LCD on top with output sockets facing the head. | Insert the leads before closing the tail. Test access to the underside switch and clearance at the rear posts. |
| 74–92 | Tail bends down, then turns up at the tip. Three pairs of white panels on the tail, two on the body. | A 33° rearward inclination and the panel offsets are estimates. Shorten the effective drop by changing the hinge angle if the tip touches the floor. Check the nearest crossed beam against each flank. |
| 93–114 | Medium motor, right-angle gear pair, lower jaw, snout and infrared sensor. | The 12T and 20T single bevels lie on perpendicular axes. Gear depth, cam angle and the inner offsets of the red jaw blocks are estimates. Seat the large gear while the fork is accessible, then swing the jaw by hand. Neither cheek should force the shafts apart. |
| 115–125 | Two transverse blades above the infrared window, four spread blades in the crest and final white neck panels. | The crest pitch and cheek attachment are inferred. Keep the blade edges, white tips and slack lead outside the sensor window. Try the motor tabs under the front frame before closing the neck. |

### Linkage geometry

The side-plane solution uses a one-stud crank, a four-stud elbow, five pitches from the upper hinge to the crank, and three more to the rocker ball. For the front linkage, relative to its drive centre in Y,Z, the upper hinge is at approximately (−2.849, −3.192), the lower rocker ball at (3.309, 1.915) and the ankle ball at (6.654, 9.182). The joint centres are eight pitches apart. The opposite linkage reverses Z. The generator checks those distances and the span of the bent upper leg. These are planar checks for one pose. The lateral spacing of the two bent rails, bush positions and hidden fixings still need a trial build. There is no full swept-volume or load test.

### Leads and sorting

The 35 cm pair connects B to the left and C to the right large motor when looking from tail to head (page 68). A 25 cm lead connects the switch to input 1 (page 69). Route the 50 cm A lead under the belly to the jaw motor, leaving the plug available until page 122 (pages 71 and 122). The remaining 25 cm lead joins infrared to input 4 (pages 122–123). No colour sensor appears in this assembly. Wires, labels, batteries and panel stickers are omitted from the geometry.

The part quantities fit within [John Holbrook’s 31313 list](https://www.johnholbrook.us/LEGO/sets/31313.ldr) after matching the four low-friction pins (`32556a` here, `32556` in the list) and treating the two white knee guards as colour 151. On pages 14 and 26 the printed 5 label is ambiguous. The collar beside the red bush identifies the two dark grey 5.5L stop axles (`32209`). The other nine shafts on pages 15, 22, 78, 95, 99, 103 and 109 are plain light grey 5L. Use the long blue 3L pins through the white panels and red block on pages 88 and 92.

A spot check of pin and shaft centres identified the intentional overlap at the tail hinge on page 75. Each end of the 3L axle fits into a red pin's bush. The static placements still need a physical check for interference at the flanks, tail, gearbox, jaw and rocker stacks. Small fittings may have gaps or overlaps.
