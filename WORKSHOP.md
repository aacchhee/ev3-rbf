# Workshop builds

The [Telegraph and Printer](https://www.youtube.com/watch?v=dIgSKPzLC9g)
and [LuuMa EV3](https://www.youtube.com/watch?v=6xCd55oSgO4) are Jason
Allemann's designs at JK Brickworks. The creator describes using 31313
for the printer and for LuuMa's core. The original Python lessons here
use project wiring, simulated inputs and **unverified** motion settings.
They do not redistribute the creator's programs or instructions. Keep them
offline. The core, housing, switch arrangement, mechanical travel and pen
pressure need separate verification.

```powershell
python -m examples workshop
python -m examples telegraph --api
python -m examples telegraph --steps
python -m examples luuma --csv switches.csv
```

## Telegraph and Printer

Use touch 1 as the key. A moves the pen, B moves the carriage and C feeds
paper. The reader samples up to 40 times at nominal 50 ms intervals.
One to three held samples mean dot, four or more mean dash. Six released
samples finish a letter. An unfinished, unknown or overlong sequence
returns zero. The decoder uses a leading 1 and appends 0 for a dot or 1 for
a dash. This preserves leading dots. The log contains that code and the
alphabet index. A is 1, Z is 26.

```python
from models import robot_for
from robot import brick_lesson

@brick_lesson(robot=robot_for("telegraph"))
def one_letter(r):
    bits = r.read_code()
    letter = r.letter_number(bits)
    r.log(bits, letter)
    if letter and r.button(2):
        r.print_letter(letter)
```

Printing uses an original 3 by 5 uppercase raster. `stamp()` presses and
lifts at a dot, `carriage(10)` advances one column and `feed_paper(10)`
advances one row. The example prints one letter only after a simulated
Enter press. Each row returns to its starting column. Inspect the [test
vectors](tests/test_workshop.py) for all letters and invalid sequences.

## LuuMa

Touch 1 is the switch. A operates a lever, B opens a lid and C moves a
sliding mechanism. `respond(style)` accepts styles 0 through 5 for a direct
response, delay, two directions of evasion, a pause after opening and a
pause after reaching the switch. Each response returns the axes by the
commanded amounts. `lever`, `lid` and `evade` take signed motor degrees.
The mission counts rising edges for 12 polls and logs the level and count.
Held input cannot retrigger until release. These six classroom variations
are original interpretations. Mechanical success cannot be inferred from
commanded return travel.

Use [robot_for](ROBOT_API.md) to swap cables and [the examples](examples/workshop.py)
to change the decisions. `@brick_method(max_iterations=40)` sets a local
while limit. A smaller caller limit still wins.
