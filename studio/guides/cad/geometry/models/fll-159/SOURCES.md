# WRO twin ball collector · independent variant 159

The starting points are [FLLCasts material 159](https://www.fllcasts.com/materials/159-wro-better-robot-for-collecting-ping-pong-balls) for the complete base, [160](https://www.fllcasts.com/materials/160-wro-better-robot-attachment) for the elevated container and [tutorial 168](https://www.fllcasts.com/tutorials/168-contain-and-release-ping-pong-balls-wro-elementary-2015-part-3) for the release sequence. The balls enter from above. The two chains meter the outlet. A floor pickup would be a different task.

### Assembly order for steps 3–12 and 17–22

**EN** · Keep the large motors and wheels removable from step 3. In 5–6 slide both frames over the sensor and support pins together. In 7–10 leave each pair of white rails loose. Trap the collars of the blue 3L pins between the rails at both drive feet. Press the rails onto the feet from the sides. At the motor tabs point the short blue ends out. Seat both tabs of each motor at once. In 11–12 insert the bearing pins before closing the rails. Build the two chutes separately in 17–20. Fit the crossbars before lowering the tray onto its supports and inserting the two red retainers.

**NB** · La de store motorene med hjul være avtakbare fra trinn 3. I 5–6 skyver du hver ramme over pinnene til sensoren og støtten samtidig. I 7–10 lar du de hvite skinneparene være løse. Legg kragene på de blå 3L-pinnene mellom skinnene ved begge drivfestene. Trykk skinnene på festene fra sidene. Rett de korte blå endene utover ved motorene. Fest begge tappene på hver motor samtidig. I 11–12 setter du inn lagerpinnene før du lukker skinnene. Bygg rennene hver for seg i 17–20. Fest tverrbjelkene før du senker brettet på støttene og setter i de to røde låsepinnene.

**RU** · Начиная с шага 3 оставьте большие моторы с колёсами съёмными. В шагах 5–6 наденьте каждую рамку сразу на штифты датчика и опоры. В шагах 7–10 не соединяйте белые направляющие заранее. Поместите буртики синих штифтов 3L между направляющими у обеих опор привода. Наденьте направляющие на опоры с боков. У моторов направьте короткие синие концы наружу. Наденьте оба крепления каждого мотора одновременно. В шагах 11–12 установите штифты опор осей, прежде чем соединять балки. В шагах 17–20 соберите желоба отдельно. Закрепите поперечины, затем опустите лоток на опоры и вставьте два красных фиксатора.

**DE** · Lasse die großen Motoren mit Rädern ab Schritt 3 abnehmbar. Schiebe in 5–6 jeden Rahmen zugleich auf die Sensor- und Stützstifte. Lasse in 7–10 die weißen Schienenpaare lose. Lege die Bunde der blauen 3L-Stifte an beiden Antriebsfüßen zwischen die Schienen. Drücke die Schienen seitlich auf die Füße. Die kurzen blauen Enden zeigen am Motor nach außen. Drücke je Motor beide Laschen zugleich auf. Setze in 11–12 die Lagerstifte vor dem Schließen der Schienen ein. Baue in 17–20 die Rinnen getrennt. Befestige die Querträger, senke die Wanne auf die Stützen und setze beide roten Sicherungsstifte ein.

### What changes in this build

- **Steps 1–8** replace the perimeter bumper with two open front frames and a downward colour sensor. This gives direct access to its blue centre pins. Attach the upper motor tabs before closing the front frames. The two steel balls project 3 mm less than the tyres from the nominal axle plane. The rigid model will pitch slightly on a level surface. Left and right are as seen from behind.
- **Steps 9–16** use one central right-angle coupling with two four-knob wheels and a split cross shaft. Each bearing rail has seven holes between the drive and idler positions when both ends are counted. The two 18-link loops have four straight links per run and five links per half turn. The coloured paddles are nine links apart on each loop. Offsetting the second loop's paddles by three links makes the stagger visible without power. The two axles share one sleeve. Hold the wheel on its axle before joining the sleeve.
- **Steps 17–22** replace the large undivided container with two separate slatted chutes. Each uses four frame panels, with an open top for direct inspection of one ball's path. Two crossbars connect the lower rails. Align the two red retainers through the lower inner corners. Support the opposite ends on the tall white posts during fitting. The gravity-held tray rests at 23.107° about the two red pins. This is the first contact angle on the modelled post caps, with a numerical allowance below 0.001 mm. It is not a physical tolerance. Check the post contact, sway and both catches before lifting the chassis. No competition size claim is made.

Add one light bluish grey [5405 offset knob wheel](https://www.bricklink.com/v2/catalog/catalogitem.page?P=5405) (element 6469530) to the kit pair. The black 32072 goes on the motor. The grey 5405 on the transverse axle has its four knobs moulded 45° from the cross. Keep the axle keys aligned. Centre the red 2L sleeve between the bearings, with equal lengths of the two 12L axles inside. Slide the grey wheel against its left end. This puts the grey wheel 12 mm from the crossing of the two axes and gives the knobs room to pass. Substituting a second black wheel in this pose would put the knobs in the wrong positions. The rigid drawing leaves 19.5 LDraw units of each shaft inside the sleeve. The outer bushes sit fully on the axles. Check both stops against the sprockets. The unpowered check verifies the static arrangement. Gear backlash, grip and rotation under load remain open.

### Empty check

The axle checks compare the cross orientation in each gear, bush and sprocket with its shaft. Each half turn has six hinge centres on the ten equally spaced pocket directions.

[fit.py](fit.py) checks the four post and runner surfaces, both sets of 18 hinge connections, both socket centres and both retainers from the actual CAD. A 40 mm gauge can enter each lane and move to the low lip on a prescribed line 0.4 mm clear of the slat surfaces. The centre is held above the slats for this geometric check. Gravity, drop height, paddle timing, knob engagement, chain tension, loaded stability and one-ball indexing have no physical verification. Keep power disconnected. Do not carry a load on this study.

One caster set is in the core survey. Add one 92911 socket and one 99948 steel ball. Eight tan 32002 short pins are drawn, two more than the six in the expansion inventory. The 36 black treads (LDraw 57518, inventory 42479), four sprockets, 18 white 15L beams and ten 5 × 7 frames are within the paired kit counts. Reserve four loose leads for three motors and a colour sensor.

### Inventory and reuse

Count the entries of [the parts list](parts.md) per physical robot. Compare one [LEGO Education EV3 45544](https://assets.education.lego.com/v3/assets/blt293eea581807678a/bltd9e811d9ff83b385/5f8801d5887a311d8fa19812/45544_element_survey.pdf?locale=en-us) and one [45560](https://brickset.com/inventories/45560-1). The bill uses LDraw shape IDs, for example 32278 for the 15L beam (64871), 40490 for 9L (64289), 32525 for 11L (64290), 56908 for the 43.2 mm rim (51488) and 3713 for the bush (42798). The compact EV3 body uses its standard lid. The battery, wires and payload are outside the rigid inventory.

These are original placements, diagrams and captions by ev3-rbf contributors. FLLCasts retains rights to its original material. Only public descriptions and previews were consulted. No FLLCasts files, instruction sequence or video frames are included. Keep the [part authors and licence notices](credits.json) and [LDraw attribution](../../README.md#credits-and-licences) with the drawings.

### Reproduce

Run from this folder with Python, NumPy and Node. The scratch folder must contain the [pinned LDraw library](../../../prepare.py).

```sh
python -B assemble.py SCRATCH
python -B fit.py SCRATCH/ldraw-library.zip
python -B ../../check.py SCRATCH/ldraw-library.zip model.ldr
python -B ../check_fieldguide.py fll-159 --replay SCRATCH
```

