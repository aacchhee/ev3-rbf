# Low Deck Drive · source and fit

Inspired by FLLCasts material 337. Our colour-coded rear beam separates the two eye joints from the wheel mounts. The smaller tyre pair sets the deck height. Check the extra wheels in the parts list before starting. These are independent construction choices. The linked reference identifies the inspiration.


[FLLCasts](https://www.fllcasts.com/materials/337-ev3-easy-bot-v2) · 16 August 2017 · [original view](https://d2nmr6p48f8xwg.cloudfront.net/content_pictures/pictures/000/001/988/e0e51bb4bfc0a030523bf362302fab9e72d1387cLego-Mindstorms-Easy-Bot-V2-Ev3-Fllcasts-With-Cables.png) · consulted 25 December 2026. This is the second introductory classroom model. The public preview gives one front view and no numbered sequence. The [manual](BUILD.md) therefore maps the reconstruction to visible features.

**Gather the wheel pairs first.** The [45544 survey](https://assets.education.lego.com/v3/assets/blt293eea581807678a/bltd9e811d9ff83b385/5f8801d5887a311d8fa19812/45544_element_survey.pdf?locale=en-us) lists 56 × 28 mm tyres. The preview shows a smaller wheel relative to the motor. This version uses two additional 43.2 × 22 mm tyres and two 30 × 20 mm rims. The size is inferred. Using the larger kit wheels would change the floor angle. Count 36 rigid pieces including both complete motors and the EV3 with a standard lid. Bring two loose 25 cm B/C cables too. The wiring and batteries are omitted from the drawings.

- **Steps 1–5** match the numbered sockets at the drive end, the white L brackets and the four red outer ends. The display points towards the rear. The angled grey blocks, black locking pins and exact hidden holes are inferred. Before closing either side, check the two free rearward pegs clear the sloping motor shell.
- **Steps 6–8** propose a ball support behind the motors. The underside is hidden. The blue crossbar separates the spare tips of the double pins from the rim of the cup. Confirm both socket pins seat fully and the steel ball can turn.
- **Steps 9–10** leave the drive shafts visible beyond the rims. Both wheel centres are 20 pitches apart. The frame tilts about 1.74° from level so the nominal tyres and ball meet a common plane. Check all three contacts and keep leads out of the wheels.

Rebuild from this directory with `python -B assemble.py PATH_TO_LIBRARY_FOLDER` using the [pinned archive](../../../prepare.py). These independent drawings reference LDraw parts. [Part authors and notices](credits.json) · FLLCasts retains rights to its materials.

## Transverse pin joints

The proposed pin is coaxial with the transverse eye of 87082. The flagged line represents the bounding stem axis across the empty eye. The original public preview does not show this joint. Compare the [redrawn close-up](../../../../lessons/cad-tracked/fll-337-joint.png). It uses only LDraw placements 24, 25, 26, 27 from this file, from camera `[1, -0.8, -1]`. The exceptions apply only to the two named pairs. The inferred geometry has not been checked against subscriber pages.
