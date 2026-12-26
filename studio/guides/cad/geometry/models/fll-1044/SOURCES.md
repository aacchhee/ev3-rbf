# Parallel Rail Shuttle · source and fit

Inspired by FLLCasts material 1044. Our carriage rides on two removable 29-link rails. The unloaded drawing separates the sprockets from the rail faces so the teeth can clear a full pitch. The ties and track links belong to the fixture. These are independent construction choices. The linked reference identifies the inspiration.


[FLLCasts #1044](https://www.fllcasts.com/materials/1044-five-minute-robot-rails), 22 June 2020 · [public view](https://d2nmr6p48f8xwg.cloudfront.net/content_pictures/3770/p720/c52b9eaecda483d6a26bf8c2947b37f4/Lego-Mindstorms-Ev3-Five-Minute-Robot-With-Rails-Fllcasts.png). Original design by FLLCasts. Accessed 2026-12-25. This is an independent reconstruction of the public view. Full instructions require a subscription. No numbered source steps, underside or hidden axle mounts were available for comparison.

* **1–7** follow the display, large motors, side beams and visible pin pattern. Compare the two blue ends and the black pin at each grey elbow with the picture. The short front mount sequence is shared with [Five Minute Bot](https://www.fllcasts.com/materials/265-five-minute-bot) after checking those features. The support underneath changes on this model. Rest the white feet against the lower tabs in step 7. Secure them in steps 8–10.
* **8–14** give one possible attachment for the rear pair. The front red hubs turn the first two sprockets. The two rear 9L axles run through the last holes in both the 5L and 7L supports. Check free rotation, side play, room for B/C leads and clearance to the motor housings. The rear axle line is 104 mm behind the drives. Turn each rear wheel until the notch sits over the next link bar. The drawing uses a 12° offset. Keep slack above the motors away from all four wheels.
* **15–17** reproduce the two grey end ties. Each bridge is 13L, above two 11L beams. Compare the first four pins on the front bridge with the cover before copying it at the far end. The tan axle ends are proposed locating pegs. The tracks lift off. Do not lift the assembly by the carriage.
* **18–20** reconstruct two equal rails with open ends. Measure both from the first to the last pair of pin holes. Each has **29 links** and **28 spaces × 12 mm = 336 mm** between those pairs. Each run spans 348 mm over its 29 hinge pitches. Use **144 mm** between rail centrelines at both ends. Hidden links make the count an estimate. The carriage is drawn in its final position throughout. Build the two strips off the carriage and set it down last.

The drawing shows the carriage unloaded. Its axle centres sit 20 mm above the hinge axes of the links. This small starting clearance lets the teeth enter the gaps between the links. Lower the carriage gently and let it rise and settle as the teeth pass. Holding it at a fixed height can make the teeth catch. If the carriage binds, lift it off, straighten the rails and check all four sprockets before trying again.

The ties support only the ends of the rails. Look for sag and keep both rows parallel. Check that the axle tips and cables clear the moving parts. The drawing does not predict the loaded height, grip or rolling resistance.

## Parts

The [carriage and rail list](parts.md) includes 53 rigid carriage pieces and an 80-piece fixture, with one battery already in the EV3 unit. Set aside two additional EV3 motor cables. The [45544 survey](https://assets.education.lego.com/v3/assets/blt293eea581807678a/bltd9e811d9ff83b385/5f8801d5887a311d8fa19812/45544_element_survey.pdf) lists 54 black 5-wide links, element 6014648. Add four of the five in the [45560 survey](https://le-www-live-s.legocdn.com/sc/media/files/element-surveys/ev3/45560_element_survey-4fb340a10dcf90b36b24dfc3afc3dc0c.pdf). Count each link once. No tyres or caster are fitted.

Rebuild offline with `python -B assemble.py PATH_TO_LIBRARY_FOLDER` in this folder using the pinned archive in [prepare.py](../../../prepare.py). [LDraw credits and licences](credits.json) apply to the referenced library geometry.
