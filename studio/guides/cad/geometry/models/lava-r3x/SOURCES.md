# Interleaved Walker

Inspired by the LAVA R3X walking project in [Laurens Valk’s *The LEGO MINDSTORMS EV3 Discovery Book*](https://robotsquare.com/books/ev3discovery/) and its [project list](https://robotsquare.com/books/ev3discovery/downloads/). This walker uses a parallel linkage on each side and four overlapping crossbars for its feet. The linkage design, placements, assembly sequence, illustrations and captions are original to this project.

## Parts and orientation

Compare the [parts list](parts.md) with [EV3 Home 31313, page 47](https://www.lego.com/cdn/product-assets/product.bi.core.pdf/6124045.pdf#page=47). You will need extra parts. Set aside 30 perpendicular blocks 6536, eleven 15L beams, ten 13L beams and four 8L shafts. Count each complete motor once. The CAD shows separate drive hubs to set their angles. Leave the housings sealed. Allow three EV3 leads and six AA cells separately.

The display faces forward. Read left and right looking ahead from behind the walker. Count holes from one. The first six steps are easiest with the display side up. Plug the left motor into B and the right into D. Route the shoulder lead from A up the centre of the back. Keep slack away from the leg and arm joints. The controller is inverted, so follow the port labels.

## Check the linkage before closing it

- At step 9 the left crank points back and the right points forward. On each side use the matching end of both 3L followers. All three moving pivots on one side must stay parallel. Put the short ends of the smooth tan pins into the moving levers first.
- At step 13 the right side beam sits six pitches farther forward than the left. Leave one pitch of each foot axle projecting outwards. Turn the right rear locking tab towards the front so it misses the upright pin.
- At step 16 all four soles should lie flat. Viewed from the rear, their centres run from 40 mm behind the drive axis to 8, 56 and 104 mm ahead of it. Each sole attaches to just one leg. Both soles on that leg reach five pitches past the centreline.
- At steps 18 and 19 assemble the upper rails around the motor before lowering them onto the four vertical pins. Limit the inward swing of the arms to 10° to clear the legs.

## Check the gait

Set the cranks half a turn apart. With power off, gently advance both lower shafts together as viewed from one side. The right foot should move down and back first. At a quarter turn the left foot should be clear. Both feet should be level at a half turn. Repeat on the other side. Stop if anything binds.

The design uses the soles alone for support. The offline model assumes level ground, grip at the planted foot, synchronised shafts and a pause at every transfer. Balance, stiffness and traction remain untested on hardware. No control program is included.
