"""Optional transfer to one named EV3. Never starts the program."""

import argparse
import re
import socket
import struct

import ev3_dc as ev
from ev3_dc.exceptions import NoEV3, SysCmdError
from usb.core import NoBackendError

from build import EXAMPLES, OUTPUT
from transfer import transfer


def brick_id(value: str) -> str:
    digits = value.replace(":", "").replace("-", "").upper()
    if not re.fullmatch(r"[0-9A-F]{12}", digits):
        raise argparse.ArgumentTypeError("use the 12 hex digits from Brick Info > ID")
    return ":".join(digits[i:i + 2] for i in range(0, 12, 2))


def show_info(brick: ev.EV3) -> None:
    """Read the brick's identity and devices without writing any files."""
    print(f"{brick.name}  |  firmware {brick.system.fw_version}  |  "
          f"battery {brick.battery.percentage}%")
    types = {None: "-", ev.EV3_LARGE_MOTOR: "large motor",
             ev.EV3_MEDIUM_MOTOR: "medium motor", ev.EV3_TOUCH: "touch sensor"}
    devices = brick.sensors_as_dict
    for label, index in zip("1234ABCD", (0, 1, 2, 3, 16, 17, 18, 19)):
        kind = devices[bytes([index])]
        print(f"{label}: {types.get(kind, f'type {kind}')}")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("program", choices=["info", *EXAMPLES],
                        help="use info for a read-only connection test")
    parser.add_argument("brick", type=brick_id, help="EV3 Brick Info ID or Bluetooth MAC")
    parser.add_argument("--usb", action="store_true", help="use USB instead of Bluetooth")
    args = parser.parse_args()
    if args.program != "info":
        path = OUTPUT / f"{args.program}.rbf"
        data = path.read_bytes() if path.is_file() else None
        if data != EXAMPLES[args.program]():
            parser.error("missing or outdated program, run build.py first")
    protocol = ev.USB if args.usb else ev.BLUETOOTH
    socket.setdefaulttimeout(15)
    try:
        with ev.FileSystem(protocol=protocol, host=args.brick) as fs:
            if args.program == "info":
                show_info(fs)
                return
            remote = transfer(fs, args.program, data)
    except (NoEV3, SysCmdError, NoBackendError, OSError, struct.error) as error:
        parser.exit(1, f"EV3 communication failed: {error}\n")
    print(f"Verified {remote} on {args.brick}. Start it from the EV3 File Navigation tab.")


if __name__ == "__main__":
    main()
