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


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    target = parser.add_mutually_exclusive_group()
    target.add_argument("--live", type=brick_id, metavar="ID", help="play via Bluetooth")
    target.add_argument("--upload", type=brick_id, metavar="ID", help="store on the EV3")
    parser.add_argument("--drive", action="store_true", help="allow live motor actions")
    parser.add_argument("--buttons", action="store_true", help="try the touch and loop example on 1")
    args = parser.parse_args()
    if args.drive and not args.live:
        parser.error("--drive requires --live")
    try:
        robot = buttons() if args.buttons else lesson()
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
