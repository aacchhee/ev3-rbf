# EV3MEG · static assembly study

Martijn Boogaarts designed EV3MEG for LEGO MINDSTORMS EV3 set 31313. See [the original LEGO booklet](https://www.lego.com/cdn/product-assets/product.bi.additional.extra.pdf/31313_X_EV3MEG.pdf#page=1) and [Robotsquare’s bonus model collection](https://robotsquare.com/2013/08/01/lego-mindstorms-ev3-bonus-models/). The 118-page PDF has a creation date of 23 October 2013 and SHA-256 `81a81534edac4f7a188a52a23859eb6075ae1b386e3fdf5da18938b6e7e0b0a7`. This reconstruction uses fresh placements of the [credited LDraw parts](PARTS.md). It contains no original booklet images, sticker art or third-party assembly files.

## Reading the guide

Use the PDF page numbers, counting the cover as 1. The small counters in the original restart for each subassembly. The [guide](BUILD.md) shows additions at their final locations, including groups built separately in the booklet. In particular, the first four stages show the side frames already aligned for p. 14. The second arm mirrors the first. Use the close views in the PDF when the chassis hides a pin.

| PDF pages | What to compare |
|---|---|
| 2–15 | Side rail, front wheel, rear upright and lower ball. Check the direction of the red stop pins on p. 13 before joining the rails. |
| 16–25 | First large motor, 36-tooth gear, rear wheel and the two open grey frames under the brick. |
| 26–37 | H-frame, two vertical 24-tooth gears, knob wheels, horizontal shaft and first 12-tooth pinion. The arrow on p. 29 seats the same lower knob wheel shown on p. 28. |
| 38–61 | Opposite drive and second pinion. Check the rear cross braces on p. 53 before fitting the second front rail. |
| 62–72 | Downward colour sensor, upright medium motor and the rear cover. Keep the ball ends outside the two curved white panels. |
| 73–86 | Neck, infrared sensor and inclined brick. The narrow ends of the shoulder panels point outward. Use p. 84 for the profile. |
| 87–101 and 102–118 | Elbows, short upper links, long lower links and the paired red teeth. Compare both sides on pp. 101 and 117. |

## Cable routing

* Take the 25 cm lead from the colour sensor under the brick to input 3, shown in yellow on pp. 63 and 83.
* Run a 35 cm lead down from the infrared sensor to input 4, shown in blue on pp. 78 and 83.
* The upright medium motor takes a 25 cm cable on p. 72. The side view on p. 84 shows this lead going up to the brick. The output letter is unclear there. Confirm it against the motor settings of the program you intend to run.
* Use the 25 cm cables for B on p. 85 and C on p. 86. Route them over the top, keeping the loops clear of the gears and arms.

## Accuracy and limits

Compare the [front](ev3meg-reference.png), [rear](ev3meg-rear.png) and [underside](ev3meg-underside.png). The side elevation informed the 12-stud wheelbase and roughly 39° rearward lean of the brick. Each 36-tooth wheel sits three studs above its 12-tooth pinion. Each long link spans eight studs between the nominal ball centres. Flexible cables, plugs, batteries and decorative stickers are omitted. The LDraw brick includes its battery cover as a single reference.

The arms are in an inferred open pose. Check the pin and axle engagement at the two shoulder gears, the elbow angles, the short link ends and the jaw pivots against pp. 87–117 before using the arms. The shaft depths, gear phase, panel tabs, lower frame pins, neck joints and lens clearance are approximate. Parts may intersect or leave gaps. The position checks and parts list do not establish mechanical travel, a complete stock match or a successful physical build.

## Reproduce offline

From the parent `models` directory, use the [pinned library and renderer instructions](../BONUS.md). Edit [assemble.py](assemble.py) to adjust the placements, captions or camera directions.

```sh
python -B bonus.py ev3meg --render /path/to/library-folder
python -B bonus.py ev3meg --render /path/to/library-folder --check
```

The second command checks references, orientations, stage coverage and the generated files, including byte comparisons of the drawings.
