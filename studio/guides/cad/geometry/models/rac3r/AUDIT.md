# RAC3R • RAC3 TRUCK

[Laurens Valk’s design and building instructions](https://www.lego.com/cdn/product-assets/product.bi.additional.extra.pdf/31313_X_RAC3%20TRUCK.pdf) · [Collection](https://robotsquare.com/2013/08/01/lego-mindstorms-ev3-bonus-models/) · [Reproduce](../BONUS.md)

The cover calls this truck RAC3 TRUCK. The catalogue uses RAC3R. This reconstruction follows the 32-page edition, numbered by PDF page from the cover. The file has no date in its PDF metadata. The [manual](BUILD.md) records its SHA-256 digest, inventory, and the original page span above each plate. Page 2 is the parts key. Pages 3–29 show assembly and pages 30–32 show the four 25 cm connections. No published CAD or sticker artwork was imported.

## Ball joints and parts recount

The [parts key on PDF page 2](https://www.lego.com/cdn/product-assets/product.bi.additional.extra.pdf/31313_X_RAC3%20TRUCK.pdf#page=2) shows **six black friction-pin towballs** with split round shanks and **two light bluish grey axle towballs** with cross-shaped shanks. The steps use all eight. These are distinct fasteners. The kit quantities below come from [LEGO 31313, booklet 6124045, p. 47](https://www.lego.com/cdn/product-assets/product.bi.core.pdf/6124045.pdf#page=47), SHA-256 `a5477efbebbaf75bf9932358b3e6b1d9122100932dfc0b2bcf41a85fc5a1b6d8`.

| LDraw part and colour | LEGO element | In kit | [Holbrook 31313.ldr](https://www.johnholbrook.us/LEGO/sets/31313.ldr) | PDF key | Assembly callouts | CAD |
|---|---|---:|---:|---:|---:|---:|
| 6628 black (0) | 4184169 | 6 | 4 | 6 | 6 | 6 |
| 2736 light bluish grey (71) | 4211375 | 6 | 6 | 2 | 2 | 2 |

The secondary inventory (SHA-256 `b629218867058385c66eca9790324486e55ffaf0fb471e4f7ef7d8b93b9a7ea9`) undercounts black pins by two against the LEGO booklet. All six fit the printed kit count.

| PDF page | Guide stage | New pieces | Seat shown |
|---|---:|---|---|
| 12 | 7 | 2 × 6628 | Inset 2, one between the upright pegs of each front steering block |
| 19 | 11 | 2 × 6628 | Inset 1, in the 9-hole bumper beam, one hole each side of centre |
| 23 | 14 | 2 × 6628 | Insets 2–4, pointing outwards from the upper bores of the grey split blocks on the 13-hole rail |
| 27 | 16 | 2 × 2736 | Inset 5, in the outer axle holes of the two red roof carriers |

Page 29 adds two 6L links, each joining a page 23 pin to a page 27 axle ball. The lower pins run across the cab. Their shank centres coincide with the upper bores of the split blocks. Link socket centres are within 1 LDraw unit of the corresponding ball centres in this pose. This checks alignment only.

The recount covers all parts boxes on pages 3–29, excluding the cable shown on page 20. Quantities below are new physical pieces in page order, including paired assemblies and counting rims separately from tyres. The illustrated key and repeated assembly views add nothing. Pages 30–32 show wiring only.

| Guide stages | PDF pages | Pieces per page | CAD per stage |
|---|---|---|---|
| 1–4 | 3–8 | 18 · 6 · 14+7 · 8+8 | 18 · 6 · 21 · 16 |
| 5–7 | 9–13 | 12+7 · 16 · 15+1 | 19 · 16 · 16 |
| 8–11 | 14–19 | 15+0 · 15+0 · 10 · 11 | 15 · 15 · 10 · 11 |
| 12–15 | 20–25 | 1+9 · 31 · 19+0 · 4 | 10 · 31 · 19 · 4 |
| 16–17 | 26–29 | 25+11 · 11+2 | 36 · 13 |

## Placement checks

The medium motor faces −Z. Its output is the datum. The two knob wheels are spaced two holes apart and clocked 45° apart. A 12-tooth bevel turns the 20-tooth gear on the vertical shaft. The front wheels pivot on paired pin blocks between the transverse beams. This design uses a moving tie bar in place of a toothed rack. Check the offset drive, fork and return arm on pages 4–8 before closing the front end. The rear wheels share the same ground plane as the front pair. The EV3 screen faces the rear. Keep the four short leads clear of the steering shaft. Follow the coloured B and C marks on page 31 from the rear, with port 4 for the IR receiver and A for steering.

The 276 rigid references include all four rims and tyres, three motors and the IR receiver. The counted 56 black friction pins, 18 long blue pins and 27 blue axle pins agree with the page 2 key. The short cross-block variants and the double pin at the steering column are interpretations of the callouts. The small upper handwheel is separate from the steering drive. The model omits flexible leads and stickers. The hidden pin depths, centre steering angle, tilt of the bumper skins, visor hinges, mirror stems and roof stays are inferred from the images. The visor lies across the top of the red carriers as shown on pages 27–29. Confirm the two recessed pins and hinge angle before seating it. The static placement check cannot establish exact engagement, support at every hole, freedom from interference or full lock travel. Use the original for fitting. No physical test was made.
