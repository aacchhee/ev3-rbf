# Voli · FLLCasts 761

[Original challenge by FLLCasts](https://www.fllcasts.com/materials/761-voli-lego-mindstorms-ev3-robot-measuring-volume) · 10 May 2019 · [public view](https://d2nmr6p48f8xwg.cloudfront.net/content_pictures/pictures/000/002/355/e079c718f36bafff0c73f308a3c1af033484e699LEGO-Mindstorms-Ev3-Voli-A-Robot-Measuring-Volume.png).

This independent classroom variant by ev3-rbf contributors takes its challenge from the public description and cover. FLLCasts reserves the full instructions for subscribers. The joints, order and dimensions shown here are proposed. Keep the EV3 unpowered. The drawings omit cables, plugs, batteries and decals. Each motor, sensor and EV3 with standard battery cover counts as one unit.

## A direct pivot for the room meter

FLLCasts pairs this vehicle with [a room measurement lesson](https://www.fllcasts.com/programs/6pvre1-program-for-measuring-the-volume-of-a-room) using ultrasound and rotation. The cover shows a raised fork with a bevel pair. Our version places a transverse medium motor directly in line with the sensing head. A single supported axle makes the angle easy to trace without setting the mesh or backlash of a bevel pair. Two red skids give the chassis a repeatable floor plane. The offset head also keeps the beam axis clear of the posts. Its long overhang increases bearing load, which has not been measured.

- **1–6** · Set the red skids behind the wheels. Looking into the output sockets, mount the tall post on the A side and the shorter post on the D side. The two lower black pins on each side are visible before the posts go on.
- **7–11** · Set the wheel centres 168 mm apart. The tyre bottoms and the flat red supports define the floor. The two hub centres define the axle line. Check that neither skid tips the wheels off the table.
- **12–17** · Keep both motor plugs and the sensor lead clear. Each bridge catches a black pin next to the red output. The top hole of the tall post supports the grey shaft. Seat the sensor by the cross in its rib. Check the yellow half bushes either side of the rib.

## Reference surfaces

Each LDraw unit equals 0.4 mm. The drive axle lies at Y = Z = 0. The floor is Y = 70, with positive Y down. The front wall lies toward positive Z. Use a line midway between the two ultrasonic eyes, normal to the face. At the wall setting this line is 92 mm to the A side of the chassis centre and 132 mm above the floor. The forward edge of the housing is 19.82 mm ahead of the axle. A virtual quarter turn about X points the eyes upwards. The housing datum is then 151.82 mm above the floor and 32 mm behind the axle.

For a rectangular room, mark one axle station per direction on the plan. Add the station's distance from the near wall and the housing offset to the far-wall gap. Repeat at right angles, then add the upward offset to the ceiling gap. Use the product of the three dimensions only after calibrating the acoustic origin against a known distance. The housing datum alone cannot establish measurement accuracy.

[The rigid fit test](fit.py) bounds the head across the entire proposed quarter turn. The nearest bridge end stays over 4.76 mm inside the head's lateral boundary. Cable bends, echoes, tyre compression, steering and load remain open. Leave the EV3 off.

## Inventory and reproduction

Check [all 67 placements](parts.md) against the [45544 survey](https://assets.education.lego.com/v3/assets/blt293eea581807678a/bltd9e811d9ff83b385/5f8801d5887a311d8fa19812/45544_element_survey.pdf) and [45560 survey](https://assets.education.lego.com/v3/assets/blt293eea581807678a/blt2d5a6a3dbe648199/5f8801d6b74e541ab55846d2/45560_element_survey.pdf?locale=en-us) listed for this material. Of eleven grey bushes 3713, ten come from the core kit and one from the resource set (element 4211622). The other rigid pieces and four leads fit the core quantities. The 56908 rims and 41897 tyres are the paired nominal 43.2 mm hubs and 56 mm tyres. A 32123a is a smooth yellow half bush.

Run these commands in the models directory with the [pinned archive](../../../prepare.py) named `ldraw-library.zip` in SCRATCH. Python, NumPy and Node are required.

```sh
python -B fll-761/assemble.py SCRATCH
python -B ../check.py SCRATCH/ldraw-library.zip fll-761/model.ldr
python -B fll-761/fit.py SCRATCH/ldraw-library.zip
python -B check_fieldguide.py --replay SCRATCH fll-761
```

[Independent drawings](BUILD.md) by ev3-rbf contributors using LDraw parts rendered with highlights. [Part authors and licence notices](credits.json) · [CC BY 2.0](https://creativecommons.org/licenses/by/2.0/) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
