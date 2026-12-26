# Chronos · FLLCasts 978

[Original challenge by FLLCasts](https://www.fllcasts.com/materials/978-chronos-lego-mindstorms-ev3-clock-robot) · 6 March 2020 · [public view](https://d2nmr6p48f8xwg.cloudfront.net/content_pictures/pictures/000/003/654/94c6743c0c695154df3af7d614107a09d6541f68Lego-Mindstorms-Ev3-Chronos-Clock-Robot-Fllcasts-2020-04-06.png).

This independent classroom variant by ev3-rbf contributors follows the public description and cover. FLLCasts reserves the full instructions for subscribers. The joints, order and dimensions shown here are proposed. Keep the EV3 unpowered. The drawings omit cables, plugs, batteries and decals. Each motor, sensor and EV3 with standard battery cover counts as one unit.

## Follow the two drives

The cover shows upright motors, hands between the discs, four bent white corners and an EV3 alongside. The preview leaves the mechanical coupling and most of the base obscured. Our design replaces the low foot with two open 5 × 11 risers spanning the two motors. This lets you see the motor sockets and raises the dial above the EV3. A captive 12L shaft steadies the face. Shorter pointers with red offset beams keep their swept tips away from the casings. The straight up and right pose makes the pointer lengths easy to compare.

- **1–4** · The front motor carries the 5L pointer, the rear the 7L pointer. Two disc pins transmit rotation to each beam. Each 6L axle passes through the second hole. The outer bush stops inward travel, the cross in the hub grips the shaft and two long pins hold the hand to the spacer. Leave the inner face flush. There are **zero external gear teeth**. Each output drives one hand directly, one turn to one turn. The exterior gives no count for sealed motor gearing. No mechanical time ratio is inferred.
- **5–8** · The dial attaches to the stationary forks on a third, 12L axle. Lay out the shaft pieces in the detail order before sliding the motor units in. The thin black link sits on the front of the white dial. Its half bush takes up the extra half module on that side.
- **9–14** · Lay the two long open frames along Z, one under each row of pads. Both motor housings project 29 units below the pads. The support edges leave 1 unit of clearance on each side. The EV3 belongs on the right. Check the whole left edge of its screen clears the lower white beam. Keep leads out of both hand planes.

## Clearance

With one module equal to 20 LDraw units or 8 mm, the hands are 8 mm apart at their inner faces. Keep both red spacers. The front and rear pointers occupy Z = −30 to −10 and Z = 10 to 30. In those planes and for one unit beyond either face, the fixed housing is at least 123.87 units from the axis. The longer pointer reaches at most 109.1 units. Both red spacers also clear the housing. The dial starts at radius 151 units. These are rigid CAD envelopes. Friction, motor torque, dial flex, timekeeping and lead bends are untested.

## Inventory and reproduction

Check [all 59 placements](parts.md) against the [45544 survey](https://assets.education.lego.com/v3/assets/blt293eea581807678a/bltd9e811d9ff83b385/5f8801d5887a311d8fa19812/45544_element_survey.pdf) and [45560 survey](https://assets.education.lego.com/v3/assets/blt293eea581807678a/blt2d5a6a3dbe648199/5f8801d6b74e541ab55846d2/45560_element_survey.pdf?locale=en-us) listed for this material. Take one extra 5 × 11 frame (4540797) and the four thin black links with cross ends (11478) from [45560](https://www.bricklink.com/catalogItemInv.asp?S=45560-1). All other rigid pieces and two motor leads fit 45544. The three yellow half bushes use the canonical LDraw name 32123a.

Run these commands in the models directory with the [pinned archive](../../../prepare.py) named `ldraw-library.zip` in SCRATCH. Python, NumPy and Node are required.

```sh
python -B fll-978/assemble.py SCRATCH
python -B ../check.py SCRATCH/ldraw-library.zip fll-978/model.ldr
python -B fll-978/fit.py SCRATCH/ldraw-library.zip
python -B check_fieldguide.py --replay SCRATCH fll-978
```

[Independent drawings](BUILD.md) by ev3-rbf contributors using LDraw parts rendered with highlights. [Part authors and licence notices](credits.json) · [CC BY 2.0](https://creativecommons.org/licenses/by/2.0/) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
