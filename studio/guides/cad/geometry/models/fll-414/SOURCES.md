# Twin Skid Tracker · source and fit

Inspired by FLLCasts material 414. We support the downward-facing sensor between two L beams. The two rear skids set the pitch together. This lets you check the lens gap before closing the frame. These are independent construction choices. The linked reference identifies the inspiration.


[FLLCasts material 414](https://www.fllcasts.com/materials/414-led-simple-lego-mindstorms-ev3-line-following-robot), 1 October 2017 · [rear view](https://d2nmr6p48f8xwg.cloudfront.net/content_pictures/pictures/000/001/557/e9f2b9cd1c3165667ee51059a234674d07259e12LEGO-Mindstorms-EV3-Led-Line-Follower-Fllcasts.png) · consulted 25 December 2026. Original design by FLLCasts. The full step sequence requires a subscription. These independent drawings map the public description and image to a proposed assembly order. Hidden connections and the front profile need checking against your build.

## Before starting

Use the [52 rigid pieces](parts.md) and three flexible leads. Count the EV3 with its standard battery cover as one unit. The cable paths, cells and stickers are omitted. The material lists [45544 and 45560](https://education.lego.com/en-gb/product-resources/mindstorms-ev3/downloads/whats-in-the-box/). The proposed rigid parts fit the quantities in the [45544 survey](https://assets.education.lego.com/v3/assets/blt293eea581807678a/bltd9e811d9ff83b385/5f8801d5887a311d8fa19812/45544_element_survey.pdf). Check the extra depth before substituting a rechargeable pack.

## Where to look

- **1–4** · FLLCasts describes a single sensor between the wheels. The white brackets and pin holes here are inferred. Keep the long arms beside the narrow sensor rib. The lens faces the surface and sits forward of the axle. The third hole from the bend takes the 3L axle. The next one takes a long pin.
- **5–8** · The preview shows two motors beneath an upward-facing EV3. The proposed inner rails and two bridges leave the sensor jack clear. A blue 43093 has a cross end and a round end. Put the cross down into the grey block before lowering the bridge over the round end. Route the lead before closing the top. Check that the plug clears the front bridge and the lead bends without forcing the brick up.
- **9–12** · The back shows two beam skids, red ends and a double grey bumper. The pin pattern and fork spacing are reconstructed. Feel for the blue pin through both tabs. The red collar stays outside. Press the second 11L beam onto the first only after checking both motor sockets.
- **13–15** · The grey rims and protruding axles follow the photo. Check the inner tyre faces for clearance, then match the four exposed pins to the EV3 underside. Keep the output row at the bumper end. Leave the B and C leads above the frame and bring the sensor lead to input 3. Check the screen and the full tyre width stay clear.

## Sight along the floor

In step 6, use the rearmost pair of grey eyes for the upright black pins.
Sight down both holes before seating the bridge in step 7. The other pair
stays empty. Check the two skid tips together from behind the bumper. If
one sits higher, compare the fork slots on the two motors before adjusting
the sensor.

Both 56 mm tyres and both skid tips meet a nominal plane 70 LDraw units below the drive axis. With a 20-unit module, wheel centres are 120 mm apart. Pitch the frame until the rear tips touch. The lowest point on the proposed sensor housing then sits about 3.9 mm above the plane. Check that a flat card can slide underneath without tilting the chassis. Loaded tyre compression, lead bends and moving clearances have not been tested.

From the models directory run `python -B check_fieldguide.py --replay SCRATCH fll-414`. Put the [pinned LDraw archive](../../../prepare.py) in SCRATCH first. The [generator](assemble.py) uses +Z towards the rear and +Y down. [Part credits and licences](credits.json) accompany the rendered views.

## Transverse pin joints

The proposed pin is coaxial with the transverse eye of 87082. The flagged line represents the bounding stem axis across the empty eye. The original public preview does not show this joint. Compare the [redrawn close-up](../../../../lessons/cad-tracked/fll-414-joint.png). It uses only LDraw placements 13, 15, 22, 23 from this file, from camera `[1, -0.65, 1]`. The exceptions apply only to the two named pairs. The inferred geometry has not been checked against subscriber pages.
