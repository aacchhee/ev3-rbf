"""Edit lesson() once. Choose the destination on the command line."""

import argparse
import socket

import ev3_dc as ev

from robot import Robot
from upload import brick_id, transfer


def lesson() -> Robot:
    robot = Robot()
    robot.beep(523)
    robot.wait(0.1)
    robot.beep(784, seconds=0.25)
    return robot


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    target = parser.add_mutually_exclusive_group()
    target.add_argument("--live", type=brick_id, metavar="ID", help="play via Bluetooth")
    target.add_argument("--upload", type=brick_id, metavar="ID", help="store on the EV3")
    parser.add_argument("--drive", action="store_true", help="allow live motor actions")
    args = parser.parse_args()
    robot = lesson()
    if not (args.live or args.upload):
        robot.save("Lesson.rbf")
        print("Saved Lesson.rbf")
        return

    socket.setdefaulttimeout(15)
    if args.live:
        with ev.EV3(protocol=ev.BLUETOOTH, host=args.live) as brick:
            robot.run_live(brick, allow_motion=args.drive)
    else:
        with ev.FileSystem(protocol=ev.BLUETOOTH, host=args.upload) as brick:
            print("Verified", transfer(brick, "Lesson", robot.compile()))


if __name__ == "__main__":
    main()
