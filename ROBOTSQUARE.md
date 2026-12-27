# Robotsquare · 12 Home bonus builds

[Robotsquare's collection](https://robotsquare.com/2013/08/01/lego-mindstorms-ev3-bonus-models/)
groups these LEGO 31313 designs by their creators. Some LEGO filenames
differ from the names on that page. The links below go to the individual
[LEGO building guides](https://www.lego.com/en-us/service/building-instructions/31313).
The [classes](robotsquare.py) and [Python exercises](examples/robotsquare.py)
use the same compiler and simulated inputs as the rest of the catalog.

```powershell
python -m examples robotsquare
python -m examples rac3r --keys 3 --steps
python -m examples bobb3e --keys 9 --steps
python -m examples ev3meg --csv simulated-edge.csv
python -m examples sh3ll-game --csv simulated-ball.csv
```

**Offline only.** These commands compile and replay in memory. Every
mechanism still needs a physical check of the port order, polarity, range
and starting position. The table describes our lesson wiring. A is medium
and B and C are large unless specified. For a pair the left motor comes
first. An asterisk in the listing marks optional devices. The examples
use bounded relative motion with no homing or automatic limit detection.
Treat the forklifts, arms, paddles and carriage as empty, manually
centered mechanisms. Motor release does not hold a suspended load.

## Vehicles and moving robots

| Guide and designer | Profile and wiring | Offline exercise |
|---|---|---|
| [RAC3R / RAC3 TRUCK](https://www.lego.com/cdn/product-assets/product.bi.additional.extra.pdf/31313_X_RAC3%20TRUCK.pdf) · Laurens Valk | `rac3r` · A steering, B+C rear, 4 IR | Keys 1 and 3 steer 10° in opposite directions then recenter after a short drive. Keys 5 and 8 request straight travel. |
| [ROBODOZ3R](https://www.lego.com/cdn/product-assets/product.bi.additional.extra.pdf/31313_X_ROBODOZ3R.pdf) · Mark Crosbie, Philippe “Philo” Hurbain | `robodoz3r` · C+B tracks, A blade, 1 touch, 4 IR | Set both red cranks upright. Key 9 requests a 15° blade excursion and return. By calculation 25° puts the blade on the floor. The program doesn’t use the touch sensor. Keys 5 and 8 move the tracks. By calculation key 5 drives backward, away from the blade, and key 8 forward. |
| [BOBB3E](https://www.lego.com/cdn/product-assets/product.bi.additional.extra.pdf/31313_X_BOBB3E.pdf) · Kenneth R. Madsen | `bobb3e` · C+B tracks, A fork, 4 IR | Same lesson as the dozer with a 40° fork check. No lifting test. C is the right motor seen from the screen, as in the building guide. By calculation, a positive speed drives the brick end first, away from the forks, and C is then the left track. |
| [DINOR3X](https://www.lego.com/cdn/product-assets/product.bi.additional.extra.pdf/31313_X_DINOREX.pdf) · Lasse Lauesen | `dinor3x` · B+C legs, A jaw, 1 touch, 3 color, 4 IR | Color changes gait, the beacon opens the jaw and release closes it. Key 4 checks the leg switch. Set the leg index manually. |
| [EV3D4](https://www.lego.com/cdn/product-assets/product.bi.additional.extra.pdf/31313_X_EV3D4.pdf) · Vassilis Chryssanthakopoulos | `ev3d4` · C+B wheels, 4 IR, optional A head, 1 touch, 3 color | Drive from ten simulated channel-one codes. Beacon changes the LED. Head travel is a separate class command. |
| [EV3MEG](https://www.lego.com/cdn/product-assets/product.bi.additional.extra.pdf/31313_X_EV3MEG.pdf) · Martijn Boogaarts | `ev3meg` · C+B wheels, 3 color, 4 IR | Follow a light boundary at target 45. Stop at proximity 25 or lower. The log includes the proposed turn even on the last, inhibited sample. |
| [KRAZ3](https://www.lego.com/cdn/product-assets/product.bi.additional.extra.pdf/31313_X_KRAZ3.pdf) · Marc-André Bazergui | `kraz3` · C+B tracks, A wag, 1 touch, 3 color, 4 IR | Red or touch inhibits key 5 travel and key 9 wag. |

For `rac3r`, `robodoz3r`, `bobb3e` and `kraz3`, use one remote code with
`--keys`. Code 0 is idle. The [existing dinosaur and droid lessons](examples/robots.py)
remain available as `dinosaur` and `droid`. The dinosaur uses a fixed
sequence. Try `python -m examples ev3d4 --keys 5 9 9 0` to change the droid replay.

## Mechanisms and games

| Guide and designer | Profile and wiring | Offline exercise |
|---|---|---|
| [MR. B3AM](https://www.lego.com/cdn/product-assets/product.bi.additional.extra.pdf/31313_X_MR%20B3AM.pdf) · Kenneth R. Madsen | `mr-b3am` · A feed, 3 reflection | While Enter is held, feed a beam by about one hole per step (106° on A) until reflection drops below 40, at most 17 steps. Start with the front of the beam at the sensor. The count is then close to its number of holes. Measure the limit 40 on your model first. No calibrated sorting. |
| [PLOTT3R / BANNER PRINT3R](https://www.lego.com/cdn/product-assets/product.bi.additional.extra.pdf/31313_X_BANNER%20PRINT3R.pdf) · Ralph Hempel | `plott3r` · A carriage, B pen lift, C paper | Enter tests the three axes individually with the pen removed. The 25° on B only shows that the motor turns. `pen(180)` lifts the pen when the grey rod starts at its lowest, `pen(-180)` lowers it. A full lettering program would require calibration. |
| [WACK3M](https://www.lego.com/cdn/product-assets/product.bi.additional.extra.pdf/31313_X_WACK3M.pdf) · Martyn Boogaarts | `wack3m` · paddles C, A, B, 1 touch, 4 IR | Check clearance and an initially released switch. Start with every crank at its stop. Enter lifts the center paddle with 90° on A. The next simulated touch scores a hit. No continuous hit timing. |
| [SH3LL Game / EV3 GAME](https://www.lego.com/cdn/product-assets/product.bi.additional.extra.pdf/31313_X_EV3%20GAME.pdf) · Ricardo Oliveira | `sh3ll-game` · B and C swaps, A lift | Enter performs two empty 180° swaps. Track the virtual ball from 1 to 2 to 3 in the CSV. The simulated right button guesses the last position. The lift stays idle. |
| [EL3CTRIC GUITAR](https://www.lego.com/cdn/product-assets/product.bi.additional.extra.pdf/31313_X_EL3CTRIC%20GUITAR.pdf) · Daniele Benedettelli | `el3ctric-guitar` · 1 touch, 4 IR, optional D medium | The [silent fret display](examples/interface.py) logs position, touch and a zone from 0 to 11. No audio or powered movement. The original `guitar` name works too. |

## Try the same program on two different classes

The fork and blade share the same student function. Each class supplies
its own `try_tool()` command. Both calls below produce local previews.

```python
from examples.robotsquare import bobb3e, robodoz3r

for make_lesson in (bobb3e, robodoz3r):
    print(*make_lesson().steps(), sep="\n")
```
