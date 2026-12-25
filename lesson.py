"""Edit lesson() once. Choose the destination on the command line."""

import argparse
import socket
import struct
import sys

import ev3_dc as ev

from ev3_dc.exceptions import DirCmdError, NoEV3, SysCmdError

from robot import Robot, brick_lesson
from transfer import transfer
from upload import brick_id


@brick_lesson
def lesson(robot: Robot):
    robot.beep(523)
    robot.wait(0.1)
    robot.beep(784, seconds=0.25)


@brick_lesson
def buttons(robot: Robot):
    """With EV3 or NXT touch on port 1, play the current state three times."""
    for _ in range(3):
        if robot.pressed(1):
            robot.beep(880)
        else:
            robot.beep(440)
        robot.wait(0.5)


@brick_lesson
def touch(robot: Robot):
    """Listen for a fresh press, including release if already held."""
    robot.beep(440)
    robot.wait_for_touch(port=1, timeout=5)
    robot.beep(880, seconds=0.4)


@brick_lesson
def light(robot: Robot):
    """Wait for reflected light strictly below 35 percent."""
    robot.beep(440)
    robot.wait_for_reflection(port=3, below=35, timeout=5)
    robot.beep(880, seconds=0.4)


EXAMPLES = {"buttons": buttons, "touch": touch, "light": light}


@brick_lesson
def readings(robot: Robot):
    """Record 20 reflected-light readings from port 3 without moving."""
    for _ in range(20):
        light = robot.reflection(3)
        robot.log(light)
        robot.wait(0.1)


@brick_lesson
def line(robot: Robot):
    """Experimental proportional line following on B+C using reflected light on 3."""
    target = 40
    gain = 2
    speed = 20
    for _ in range(16):
        light = robot.reflection(3)
        error = light - target
        steering = max(-60, min(60, gain * error))
        robot.log(light, error, steering)
        robot.drive(0.15, speed=speed, turn=steering)


# The original sound-only rehearsal has its own fixed set of examples.
LESSONS = {**EXAMPLES, "readings": readings, "line": line}


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    target = parser.add_mutually_exclusive_group()
    target.add_argument("--live", type=brick_id, metavar="ID", help="play via Bluetooth")
    target.add_argument("--upload", type=brick_id, metavar="ID", help="store on the EV3")
    parser.add_argument("--drive", action="store_true", help="allow live motor actions")
    examples = parser.add_mutually_exclusive_group()
    for name, example in LESSONS.items():
        examples.add_argument("--" + name, dest="example", action="store_const",
                              const=name, help=example.__doc__)
    args = parser.parse_args()
    if args.drive and not args.live:
        parser.error("--drive requires --live")
    try:
        robot = (LESSONS[args.example] if args.example else lesson)()
        print(*robot.steps(), sep="\n")
        if not (args.live or args.upload):
            robot.save("Lesson.rbf")
            print("Saved Lesson.rbf")
            return

        socket.setdefaulttimeout(5)
        if args.live and args.drive:
            print("Clear the path. The whole lesson may run after disconnect. "
                  "Wheels can roll after release.", flush=True)
        with ev.FileSystem(protocol=ev.BLUETOOTH, host=args.live or args.upload) as brick:
            if args.live:
                robot.run_live(brick, allow_motion=args.drive)
                print("Lesson completed")
            else:
                print("Verified", transfer(brick, "Lesson", robot.compile()))
    except (NoEV3, SysCmdError, DirCmdError, OSError, struct.error, RuntimeError,
            ValueError, KeyboardInterrupt) as error:
        if args.live:
            print("Check the EV3 before trying again. A started lesson can continue.",
                  file=sys.stderr)
        parser.exit(1, f"Lesson: {error or 'interrupted'}\n")


if __name__ == "__main__":
    main()
