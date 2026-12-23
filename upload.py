"""Optional transfer to one named EV3. Never starts the program."""

import argparse
import re
import socket
import struct

import ev3_dc as ev
from ev3_dc.exceptions import NoEV3, SysCmdError
from usb.core import NoBackendError

from build import EXAMPLES, OUTPUT


def brick_id(value: str) -> str:
    digits = value.replace(":", "").replace("-", "").upper()
    if not re.fullmatch(r"[0-9A-F]{12}", digits):
        raise argparse.ArgumentTypeError("use the 12 hex digits from Brick Info > ID")
    return ":".join(digits[i:i + 2] for i in range(0, 12, 2))


def transfer(fs: ev.FileSystem, name: str, data: bytes) -> str:
    """Upload only to our project directory and verify the bytes on the brick."""
    project = "../prjs/PyRBF"
    filename = f"{name}.rbf"
    path = f"{project}/{filename}"
    folders, _ = fs.list_dir("../prjs")
    if "PyRBF" not in folders:
        fs.create_dir(project)

    _, files = fs.list_dir(project)
    if any(item[0] == filename for item in files):
        if fs.read_file(path) == data:
            return path
        raise FileExistsError(f"{path} differs. Move or rename it before uploading.")

    # ev3_dc 0.9.10.2's default check can match a different file by content.
    fs.write_file(path, data, check=False)
    if fs.read_file(path) != data:
        raise OSError(f"read-back mismatch at {path}. Do not run this copy.")
    return path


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
