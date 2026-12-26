# Crossrail Cart · source and fit

Inspired by FLLCasts material 282. We mount the socket on the lower of two 13L cross rails. Twin spacers support the display separately, so the cup can be inspected from below. These are independent construction choices. The linked reference identifies the inspiration.


[FLLCasts material 282](https://www.fllcasts.com/materials/282-lego-mindstorms-castor-bot-building-instruction), 10 May 2017 · [original image](https://d2nmr6p48f8xwg.cloudfront.net/content_pictures/pictures/000/001/574/f8a11d127e662e88812962a0cb0d47e1fa2a7e93Lego-Mindstorms-Ev3-Castor-Bot-Fllcasts.png) · [FLLCasts lesson 429](https://www.fllcasts.com/tutorials/429-ev3-phi-building-castor-bot-intro) · [LEGO Education 45544 element survey](https://assets.education.lego.com/v3/assets/blt293eea581807678a/bltaf75c010020dcf87/5ec7f38823113b7a82b6e834/ev3-design-engineering-element-survey.pdf?locale=en-us). Consulted 25 December 2026.

## What the drawings show

The public image establishes an upward display, A–D over the drive wheels, large motors below, white double bends and four red pins at the opposite end. The introduction describes a rear ball and two 13L beams. Its demonstration substitutes two 15L beams. Count only the two grey 13L beams in this build.

These are independent assembly steps from the public preview. The subscriber sequence, underside and hidden fasteners were unavailable. Steps 1–4 propose two cross rails and a cup on the lower rail. Steps 5–8 propose a front support under the EV3. The 3L pins there span a beam, spacer and EV3 mounting hole. Steps 9–11 recover the side outline and wheel arrangement. The selected holes, pin lengths and spacing are a reconstruction. Before adding the tyres, check that both white arms reach the lower motor crosses without bending.

## Check the stance

Before step 8, look along both 9L beams from the screen end. Each black spacer
covers holes 7–9. Its blue pin must project one hole pitch above hole 9. Lower the
EV3 straight onto the two exposed tips before fitting the white side braces.
The rear socket uses the two holes either side of the centre of the lower 13L
beam. Keep that centre free. The Five Minute Bot uses a different support.

- One stud pitch is 20 LDraw units or 8 mm. The wheel centres are 300 units apart. The 56 mm tyres put the floor 70 units below the drive axis. Leave the recesses facing out and a gap between the tyres and side braces.
- In the chassis frame the ball centre is 240 units behind and 20 below the drive axis. A rear-down pitch of about 6.6° brings the 22.5-unit radius ball to the same plane as both tyres. The socket and ball share their centre. Two black pins run longitudinally through the socket ears into the lower cross rail. Look underneath for an unobstructed lip. These are rigid nominal dimensions. Rolling, snap fit and loaded clearance are untested.
- Plan two motor leads to B and C along the top edges, clear of the tyres, screen and ball. The [parts list](parts.md) counts 51 rigid pieces, including one complete EV3 and two complete motors. Allow two additional flexible leads. No cable geometry or alternate beams are in the count.

## Rebuild offline

From the parent models folder run `python -B fll-282/assemble.py PATH_TO_LIBRARY_FOLDER` with the [pinned archive](../../../prepare.py) in that folder. The [editable placements](assemble.py), [step map](steps.json) and [views](cameras.json) use +Z forward and +Y down. Original design credited to FLLCasts. New diagrams use official [LDraw parts and credits](credits.json) under [CC BY 2.0](https://creativecommons.org/licenses/by/2.0/) and [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) as listed. No original instruction artwork is included.
