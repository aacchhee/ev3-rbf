"""Launch a hardware-tested reference once, without changing the stored file."""

import argparse
from hashlib import sha256
import socket
import struct

import ev3_dc as ev
from ev3_dc.exceptions import DirCmdError, NoEV3, SysCmdError

from runner import run_verified, start_once, wait_idle
from upload import brick_id


# Both images were run on V1.09E. Older Drive2s images are intentionally excluded.
VERIFIED = {
    "Chime": "c3e298c0554fe93a2836edd3f36a25b69021c5ba771fbf13a45daa92c38ee5d6",
    "Drive2s": "a05ab046a1e2a40e2fa8b30659c7d004a31c698a7dc9bc24f6a77cde9848234a",
}


def run_once(brick, name, *, allow_motion=False):
    if name not in VERIFIED:
        raise ValueError("example has no hardware approval")
    if name == "Drive2s" and allow_motion is not True:
        raise PermissionError("raise the wheels and add --drive to allow movement")
    path = f"../prjs/PyRBF/{name}.rbf"
    data = brick.read_file(path)
    if sha256(data).hexdigest() != VERIFIED[name]:
        raise RuntimeError(f"{path} does not match the tested image")
    if name == "Drive2s":
        devices = brick.sensors_as_dict
        if any(devices[p] != ev.EV3_LARGE_MOTOR for p in (ev.PORT_B_SENSOR, ev.PORT_C_SENSOR)):
            raise RuntimeError("the reference drive expects two large motors on B and C")
        print("The drive can continue after disconnect. Wheels can roll after release.", flush=True)
        run_verified(brick, path, len(data), (ev.PORT_B, ev.PORT_C), steps=1, budget_ms=2800)
        print("Drive2s completed")
        return
    wait_idle(brick, ())
    start_once(brick, path, len(data))
    print("Chime started. This original file has no completion signal.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("program", choices=VERIFIED)
    parser.add_argument("brick", type=brick_id)
    parser.add_argument("--drive", action="store_true", help="allow physical movement")
    args = parser.parse_args()
    if args.program == "Drive2s" and not args.drive:
        parser.error("raise the wheels before adding --drive")
    socket.setdefaulttimeout(5)
    try:
        with ev.FileSystem(protocol=ev.BLUETOOTH, host=args.brick) as fs:
            run_once(fs, args.program, allow_motion=args.drive)
    except (NoEV3, SysCmdError, DirCmdError, OSError, struct.error, RuntimeError,
            KeyboardInterrupt) as error:
        parser.exit(1, f"{error or 'Interrupted'}. Check the EV3 before trying again.\n")
