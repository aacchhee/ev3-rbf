"""Build and trace examples in memory. This command has no brick connection."""

import argparse
from dataclasses import dataclass
from pathlib import Path
import sys

from examples import classroom, control, cube
from examples.catalog import DEMOS, REMOTE, STICKERS, ir
from models import (BONUS_MODELS, BUILDERS, COMMUNITY_PROFILES, EXAMPLE_PROFILES, FLL_MODELS, KINDS,
                    PROFILES, STANDARD_MODELS, WORKSHOP)
from outcomes import Result
from readings import Readings, decode
from recording import LOG_PATH
from vm_trace import trace


COLLECTIONS = {"sets": STANDARD_MODELS, "ev3dev2": EXAMPLE_PROFILES, "workshop": WORKSHOP,
               "builders": BUILDERS,
               "community": {**COMMUNITY_PROFILES, **BONUS_MODELS, **FLL_MODELS},
               "ev3lessons": COMMUNITY_PROFILES, "robotsquare": BONUS_MODELS, "fllcasts": FLL_MODELS}
SINGLE_KEY = {"wytch3", "porter", "flipper-sumo", "rac3r", "robodoz3r", "bobb3e", "kraz3"}


@dataclass
class Replay:
    image: bytes
    events: list
    data: Readings | None
    steps: list[str]


def replay(name, *, keys=None, jog=None):
    name = PROFILES[name].lesson if name in PROFILES else name
    demo = DEMOS[name]
    lesson = classroom.jog(*jog) if jog else demo.lesson()
    image, status, files = lesson.compile(), bytearray(4), {}
    inputs = demo.inputs
    if keys is not None:
        if not 1 <= len(keys) <= 10 or any(type(k) is not int or k not in range(12) for k in keys):
            raise ValueError("expected one to ten remote codes from 0 through 11")
        padded = tuple(keys) + (0,) * (10 - len(keys))
        if name in ("web", "droid", "ball", "spinner", "claw", "tracker", "hammer"):
            inputs = ir(padded)
        elif name in SINGLE_KEY:
            if len(keys) != 1:
                raise ValueError(f"{name} takes one remote code")
            inputs = {**inputs, **ir(keys)}
        elif name == "balance-remote":
            inputs = {**inputs, **ir(tuple(key for key in padded for _ in range(6)))}
        else:
            raise ValueError("use --keys with a remote-control example")
    model = next((m for m in PROFILES.values() if m.lesson == name), None)
    types = {} if not model else {
        "ABCD".index(p): KINDS[role][0] for p, role in model.wiring.items() if p in "ABCD"
    }
    events = trace(image, inputs=inputs, buttons=demo.buttons, mask=lesson.motor_mask, motor_types=types,
                   reply=status, files=files, busy_ticks=None)
    if status[3] != Result.DONE:
        raise ValueError(f"{name} step {status[1]} failed with code {status[3]}")
    data = decode(files[LOG_PATH]) if files else None
    return Replay(image, events, data, lesson.steps())


def companions(name, keys, data):
    if name.startswith("balance-") or name == "gyro-boy":
        if name == "gyro-boy":
            keys = [row[-1] for row in data.rows]
        pattern = name == "balance-drive"
        rows = control.balance(keys or ([1] if pattern else REMOTE), pattern)
        print("PC model   ms   command   tilt(deg)   position(m)   yaw(deg)")
        for row in rows:
            print(*row, sep="  ")
    elif name == "tune":
        scores = control.tune()
        cost, p, i, d = scores[0]
        print(f"PC model   {len(scores)} combinations   cost {cost}   "
              f"Kp {p/10:g}   Ki {i/10:g}   Kd {d/10:g}")
    elif name == "cube":
        solution(STICKERS)
    elif name == "web":
        print("Open examples/remote.html locally to make your own --keys command.")


def solution(state):
    turns = cube.solve(state)
    print("PC solution", " ".join(turns) or "already solved")
    for turn, actions, degrees in cube.plan(turns):
        print(turn, *actions, "clamp", degrees, "motor degrees", "release")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("name", nargs="?", default="list", metavar="NAME",
                        help="list, all, " + ", ".join(COLLECTIONS) + " or one example name",
                        choices=["list", "all", *COLLECTIONS, *dict.fromkeys([*DEMOS, *PROFILES])])
    parser.add_argument("--find", help="filter a collection by name, material number or device")
    parser.add_argument("--steps", action="store_true", help="print the student preview")
    parser.add_argument("--api", action="store_true", help="list methods for a catalog profile")
    parser.add_argument("--build", type=Path, help="save a new local .rbf")
    parser.add_argument("--csv", type=Path, help="new file for simulated sensor readings")
    parser.add_argument("--keys", type=int, nargs="+", help="replay one to ten IR codes")
    parser.add_argument("--port", choices=tuple("ABCD"), help="jog motor letter")
    parser.add_argument("--degrees", type=int, help="jog signed travel")
    parser.add_argument("--speed", type=int, help="jog percent")
    parser.add_argument("--scan", type=Path, help="cube sticker CSV")
    parser.add_argument("--white", type=Path, help="cube calibration CSV")
    args = parser.parse_args()
    if args.find and args.name not in COLLECTIONS:
        parser.error("use --find with a collection such as fllcasts")
    if args.api and (args.name not in PROFILES or any(v is not None and v is not False
                    for k, v in vars(args).items() if k not in ("name", "api"))):
        parser.error("use --api alone with a robot profile")
    if args.name in PROFILES:
        model = PROFILES[args.name]
        print(model.name, model.kit, model.ports() or "Brick buttons only", "  (* optional)")
        if args.name in FLL_MODELS:
            print("FLLCasts exercise defaults. Physical wiring is unverified.")
        if args.api:
            cls = model.configure()
            print(f'OFFLINE    {cls.chassis}    robot_for("{args.name}")')
            for name in cls.api():
                print(f"  robot.{name}{cls.signature(name)}")
            return
        args.name = model.lesson
    if args.name in ("all", "list", *COLLECTIONS) and (args.build or args.csv or args.keys):
        parser.error("choose one example for file output or remote input")
    if args.build and args.build.suffix.lower() != ".rbf":
        parser.error("choose a new .rbf file")
    if args.csv and args.csv.suffix.lower() != ".csv":
        parser.error("choose a new .csv file")
    jog = None
    if any(arg is not None for arg in (args.port, args.degrees, args.speed)):
        if args.name != "jog":
            parser.error("use --port, --degrees or --speed with jog")
        jog = (args.port or "A", 90 if args.degrees is None else args.degrees,
               20 if args.speed is None else args.speed)
    print("OFFLINE    No EV3 connection.")
    try:
        if args.scan or args.white:
            if (args.name != "cube" or not (args.scan and args.white)
                    or args.csv or args.build or args.keys or args.steps):
                parser.error("use cube --scan stickers.csv --white white.csv on its own")
            print("Reading the two supplied CSVs for PC analysis only.")
            solution(cube.classify(args.scan, args.white))
            return
        if args.name in COLLECTIONS:
            print("Choose a model with python -m examples NAME. * means optional.")
            if args.name in ("fllcasts", "community"):
                print("FLLCasts ports are exercise defaults. Check the build guide before wiring.")
            found = False
            for name, model in COLLECTIONS[args.name].items():
                row = f"{str(model.kit):7}  {name:17} {model.name:23} {model.ports() or 'Brick buttons only'}"
                if name in FLL_MODELS:
                    row += "  " + model.lesson
                if not args.find or args.find.casefold() in row.casefold():
                    print(row)
                    found = True
            if not found:
                print("No matching models.")
            if args.name == "sets":
                print("Other collections include ev3lessons, robotsquare and fllcasts.")
            elif args.name in ("community", "ev3lessons"):
                print("NXT+EV3 means an EV3 conversion. These files require an EV3 brick.")
            return
        if args.name == "list":
            for name, demo in DEMOS.items():
                print(f"{name:18} {demo.description}")
            return
        print("Inputs and timing are simulated.")
        for name in DEMOS if args.name == "all" else (args.name,):
            run = replay(name, keys=args.keys, jog=jog)
            count = len(run.data.rows) if run.data else 0
            print(f"{name:18} {len(run.image):5} bytes  {count:3} rows  {DEMOS[name].description}")
            if args.steps:
                print(*run.steps, sep="\n")
            if args.name != "all":
                for event in run.events:
                    if event[0] in ("show", "led", "time", "step", "sync", "step_sync", "stop",
                                    "pixel", "line", "clear"):
                        print("  ", *event)
                if run.data:
                    run.data.write_csv(sys.stdout)
            companions(name, args.keys, run.data)
            if args.csv:
                if not run.data:
                    parser.error("choose an example that records readings")
                with args.csv.open("x", encoding="utf-8", newline="") as output:
                    run.data.write_csv(output)
            if args.build:
                with args.build.open("xb") as output:
                    output.write(run.image)
                print("Local image only. Simulated inputs are never embedded.")
    except (ValueError, OSError) as error:
        parser.exit(1, f"Example error: {error}\n")


if __name__ == "__main__":
    main()
