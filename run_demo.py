"""Start one verified, already uploaded example via Bluetooth and monitor its status."""

import argparse
from hashlib import sha256
import socket
import struct
import time

import ev3_dc as ev

from upload import brick_id


# Only allow the exact two images tested on hardware. No automatic retries.
VERIFIED = {
    "Chime": "c3e298c0554fe93a2836edd3f36a25b69021c5ba771fbf13a45daa92c38ee5d6",
    "Drive2s": "1298549adb0a354800f49f869f6a0f1c5eae40f25544edeeeb8763fa1eb86489",
}


def status(brick):
    ops = b"".join((
        ev.opProgram_Info, ev.GET_STATUS, ev.USER_SLOT, ev.GVX(0),
        ev.opProgram_Info, ev.GET_PRGRESULT, ev.USER_SLOT, ev.GVX(1),
        ev.opOutput_Read, ev.LCX(0), ev.LCX(1), ev.GVX(2), ev.GVX(4),
        ev.opOutput_Read, ev.LCX(0), ev.LCX(2), ev.GVX(3), ev.GVX(8),
    ))
    reply = brick.send_direct_cmd(ops, global_mem=12, sync_mode=ev.SYNC)
    return struct.unpack("<ccbb", reply[:4])  # state, result, B and C speeds


def run_once(brick, name):
    path = f"../prjs/PyRBF/{name}.rbf"
    if sha256(brick.read_file(path)).hexdigest() != VERIFIED[name]:
        raise RuntimeError(f"{path} does not match the tested image")
    if name == "Drive2s":
        motors = brick.sensors_as_dict
        if any(motors[p] != ev.EV3_LARGE_MOTOR for p in (ev.PORT_B_SENSOR, ev.PORT_C_SENSOR)):
            raise RuntimeError("remote drive test expects large motors on B and C")
    state, _, b, c = status(brick)
    if state != ev.STOPPED or b or c:
        raise RuntimeError("user program or motors already active")

    # LOAD_IMAGE returns the image size and pointer in two DATA32 locals.
    command = b"".join((
        ev.opFile, ev.LOAD_IMAGE, ev.USER_SLOT, ev.LCS(path), ev.LVX(0), ev.LVX(4),
        ev.opProgram_Start, ev.USER_SLOT, ev.LVX(0), ev.LVX(4), ev.LCX(0),
    ))
    start = time.monotonic()
    brick.send_direct_cmd(command, local_mem=8, sync_mode=ev.SYNC)
    while time.monotonic() - start < 6:
        time.sleep(0.15)
        state, result, b, c = status(brick)
        print(f"{time.monotonic() - start:.2f}s  state={state.hex()}  "
              f"result={result.hex()}  B={b}%  C={c}%")
        if state == ev.STOPPED:
            if result != ev.OK:
                raise RuntimeError("EV3 program did not complete successfully")
            if b == c == 0:
                return
    raise TimeoutError("could not verify completion and idle motors")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("program", choices=VERIFIED)
    parser.add_argument("brick", type=brick_id)
    parser.add_argument("--drive", action="store_true", help="allow physical movement")
    args = parser.parse_args()
    if args.program == "Drive2s" and not args.drive:
        parser.error("clear the path or lift the wheels before adding --drive")
    socket.setdefaulttimeout(15)
    with ev.FileSystem(protocol=ev.BLUETOOTH, host=args.brick) as fs:
        run_once(fs, args.program)
