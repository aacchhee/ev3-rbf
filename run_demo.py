"""Launch the original hardware-verified Chime once from the brick."""

import argparse
from hashlib import sha256
import socket

import ev3_dc as ev

from runner import start_once, wait_idle
from upload import brick_id


# The new Drive2s image requires separate bench verification.
VERIFIED = {
    "Chime": "c3e298c0554fe93a2836edd3f36a25b69021c5ba771fbf13a45daa92c38ee5d6",
}


def run_once(brick, name):
    if name not in VERIFIED:
        raise ValueError("example has no hardware approval")
    path = f"../prjs/PyRBF/{name}.rbf"
    data = brick.read_file(path)
    if sha256(data).hexdigest() != VERIFIED[name]:
        raise RuntimeError(f"{path} does not match the tested image")
    wait_idle(brick, ())
    start_once(brick, path, len(data))
    print("Chime started. This original file has no completion signal.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("program", choices=VERIFIED)
    parser.add_argument("brick", type=brick_id)
    args = parser.parse_args()
    socket.setdefaulttimeout(5)
    with ev.FileSystem(protocol=ev.BLUETOOTH, host=args.brick) as fs:
        run_once(fs, args.program)
