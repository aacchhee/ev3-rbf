# WRO box collector · independent variant 185

The challenge is from [FLLCasts material 185](https://www.fllcasts.com/materials/185-wro-box-collecting-robot). [Tutorial 196](https://www.fllcasts.com/tutorials/196-wro-junior-high-2015-treasure-hunt-part-1-collection-boxes) describes a two-motor chassis, a motorised pickup, front sensing and an internal compartment emptied through a door with two red retainers. This separate build uses the two chains as side drives for a narrow, rubber-covered central roller. A short pivoting ramp leads to a slatted hatch.

### Assembly order for steps 3–14 and 20–22

**EN** · Keep the large motors and wheels removable from step 3. In 5–6 build the gyro bridge first, then press each loose white mast onto both the black and blue pins. In 7–14 keep the sides apart. Fit the grey hatch pivots, pin the motor cheeks to the posts and braces, and thread the 9L axle through the ramp and bushes before the caster cups block access. Close the rails over the axle ends and pins. Fit the red locks. Point the short blue ends out and seat both motor tabs together on each side. In 20–22 build both sensor units first, then press each 13L rail onto the post and sensor pins together.

**NB** · La de store motorene med hjul være avtakbare fra trinn 3. I 5–6 bygger du gyrobroen først og trykker hver løse hvite mast på de svarte og blå pinnene samtidig. Hold sidene fra hverandre i 7–14. Sett i de grå hengselpinnene i luken, fest motorens sideplater til stolpene og avstiverne og tre 9L-akselen gjennom rampen og bøssingene før kuleholderne sperrer veien. Før skinnene over akselendene og pinnene. Sett i de røde låsepinnene. Rett de korte blå endene utover og trykk på begge motorfestene samtidig på hver side. I 20–22 bygger du begge sensorenhetene først og trykker hver 13L-skinne på stolpe- og sensorpinnene samtidig.

**RU** · Начиная с шага 3 оставьте большие моторы с колёсами съёмными. В шагах 5–6 сначала соберите перемычку с гиродатчиком. Наденьте каждую белую стойку сразу на чёрные и синие штифты. В шагах 7–14 держите боковины раздвинутыми. Установите серые штифты шарнира люка, закрепите накладки мотора на стойках и распорках и проденьте ось 9L через пандус и втулки, пока держатели шаров не закрыли доступ. Наденьте направляющие на ось и штифты. Вставьте красные фиксаторы. Направьте короткие концы синих штифтов наружу и наденьте оба крепления каждого мотора одновременно. В шагах 20–22 сначала соберите оба узла датчиков, затем наденьте каждую балку 13L сразу на штифты стоек и датчиков.

**DE** · Lasse die großen Motoren mit Rädern ab Schritt 3 abnehmbar. Baue in 5–6 zuerst die Gyrobrücke. Drücke jeden losen weißen Mast zugleich auf die schwarzen und blauen Stifte. Halte die Seiten in 7–14 auseinander. Setze die grauen Gelenkstifte der Klappe ein, befestige die Motorwangen an Stützen und Streben und führe die 9L-Achse durch Rampe und Buchsen, bevor die Kugelhalter den Zugang versperren. Schiebe die Schienen über Achsenden und Stifte. Setze die roten Sicherungen ein. Richte die kurzen blauen Enden nach außen und drücke je Motor beide Laschen zugleich auf. Baue in 20–22 beide Sensoreinheiten zuerst. Drücke jede 13L-Schiene zugleich auf die Stifte der Stützen und Sensoren.

### What changes in this build

- **Steps 1–8** put the gyro above the rear display. The outer mast spacers separate the tall beams from the two frame corners. The lower rails leave an open inspection route between the belts. The two steel balls are 3 mm above the drawing's nominal tyre contact plane. Check pitch and stability on a supported, empty chassis.
- **Steps 9–12** show the hinge, then the front locks, before the belts surround the compartment. Three short slats leave the ramp end clear. The smooth grey hinge pair and two red locking pins are four pitches apart. The ramp pivots on a separate 9L axle. Its projected change in height is three pitches over four forward.
- **Steps 13–19** use two four-knob wheels and a common split upper shaft between parallel 30-link loops. The sprocket centres form a 9–12–15 triangle. Each link spans 12 mm between hinges, so each straight run takes ten links. Keep all four sprockets square to the axle keys. The 36.87° slope differs from one tooth pitch by 0.87°. The first hinge on each arc takes up that difference. The central roller can be reached from below without removing the motor. Support the upper shaft before joining the coupling.
- **Steps 20–22** put the ultrasonic head and colour sensor five pitches apart above the approach. The downward orientation and heights are proposed. A sight line through the inlet does not establish an optical range or working distance.

Add one light bluish grey [5405 offset knob wheel](https://www.bricklink.com/v2/catalog/catalogitem.page?P=5405) (element 6469530) to the kit pair. The black 32072 goes on the motor. The grey 5405 on the transverse axle has its four knobs moulded 45° from the cross. Keep the axle keys aligned. Centre the red 2L sleeve between the bearings, with equal lengths of the two 12L axles inside. Slide the grey wheel against its left end. This puts the grey wheel 12 mm from the crossing of the two axes and gives the knobs room to pass. Substituting a second black wheel in this pose would put the knobs in the wrong positions. The rigid drawing leaves 19.5 LDraw units of each shaft inside the sleeve. The outer bushes sit fully on the axles. Check both stops against the sprockets. The unpowered check verifies the static arrangement. Gear backlash, grip and rotation under load remain open.

### Empty check

The axle checks compare the cross orientation in each gear, bush and sprocket with its shaft. Each half turn has six hinge centres on the ten equally spaced pocket directions.

[fit.py](fit.py) reads the CAD and verifies both closed loops, both sensor locations, the rubber wheels, hinge pins and catches. The nominal table plane is 28 mm below the drive axis. An upright 20 mm gauge clears the relaxed roller by 0.8 mm. Its swept envelope from the sensor end to the ramp has a minimum separating gap of 0.44 mm. The roller throat is only 20.8 mm high. Taller boxes would require deflection or a changed bracket position. The gauge is a design check and does not identify the contest cube size. Traction, transfer up the slope, storage capacity, hinge sweep against adjacent parts and loaded stability are open.

Support the chassis level for this check. The 20 mm gauge passes in this position only. Keep the casters off the table. At just 0.15° nose down the step 12 ramp touches the table with 2.623 mm still under the casters. If the chassis tips until the casters touch (about 1.2°), the free ramp must pivot. Holding the ramp fixed would put its tip about 3.09 mm below the tabletop and leave only 16.78 mm beneath the step 16 roller.

The hatch has 8 mm nominal clearance with the catches in. In a virtual pose it clears the table by about 0.42 mm at 10° and crosses the table by 3.25 mm at 15°. Keep it closed on the table. Inspect with power disconnected and the model supported. Do not test the roller with fingers or objects.

The bill needs two caster sets, 60 black track links and 14 light grey 3L beams. In addition to the kit pair, allow one 92911 socket and 99948 ball, one extra 57518 link (inventory 42479) and four extra light grey 32523 beams. Four spare blue or yellow 3L beams can replace the latter by shape. Count the black tyres 2815 separately from the 4185b pulleys. Set aside six loose leads for the three motors and three sensors.

### Inventory and reuse

Count the entries of [the parts list](parts.md) per physical robot. Compare one [LEGO Education EV3 45544](https://assets.education.lego.com/v3/assets/blt293eea581807678a/bltd9e811d9ff83b385/5f8801d5887a311d8fa19812/45544_element_survey.pdf?locale=en-us) and one [45560](https://brickset.com/inventories/45560-1). The bill uses LDraw shape IDs, for example 32278 for the 15L beam (64871), 40490 for 9L (64289), 32525 for 11L (64290), 56908 for the 43.2 mm rim (51488) and 3713 for the bush (42798). The compact EV3 body uses its standard lid. The battery, wires and payload are outside the rigid inventory.

These are original placements, diagrams and captions by ev3-rbf contributors. FLLCasts retains rights to its original material. Only public descriptions and previews were consulted. No FLLCasts files, instruction sequence or video frames are included. Keep the [part authors and licence notices](credits.json) and [LDraw attribution](../../README.md#credits-and-licences) with the drawings.

### Reproduce

Run from this folder with Python, NumPy and Node. The scratch folder must contain the [pinned LDraw library](../../../prepare.py).

```sh
python -B assemble.py SCRATCH
python -B fit.py SCRATCH/ldraw-library.zip
python -B ../../check.py SCRATCH/ldraw-library.zip model.ldr
python -B ../check_fieldguide.py fll-185 --replay SCRATCH
```
