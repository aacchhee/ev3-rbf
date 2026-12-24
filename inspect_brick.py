"""Show connected devices and their current readings without starting a lesson."""

import argparse
import math
import socket
import struct
import time

import ev3_dc as ev
from ev3_dc.exceptions import DirCmdError, NoEV3
from usb.core import NoBackendError

from models import PROFILES
from rbf import Program
from upload import brick_id


DEVICES = {
    ev.EV3_TOUCH: "EV3 Touch", ev.EV3_COLOR: "EV3 Color",
    ev.EV3_ULTRASONIC: "EV3 Ultrasonic", ev.EV3_GYRO: "EV3 Gyro",
    ev.EV3_IR: "EV3 Infrared", ev.NXT_TOUCH: "NXT Touch",
    ev.NXT_LIGHT: "NXT Light", ev.NXT_ULTRASONIC: "NXT Ultrasonic",
    ev.NXT_TEMPERATURE: "NXT Temperature", ev.NXT_SOUND: "NXT Sound",
    ev.NXT_COLOR: "NXT Color", ev.EV3_LARGE_MOTOR: "EV3 Large",
    ev.EV3_MEDIUM_MOTOR: "EV3 Medium", 125: "Identifying", 126: "-",
    127: "Device error",
}
COLORS = ("No color", "Black", "Blue", "Green", "Yellow", "Red", "White", "Brown")
# Little-endian VM globals. Align each DATAF and DATA32 to four bytes.
SENSOR = struct.Struct("<BBBx f 16s 8s")
MOTOR = struct.Struct("<BBbx i")


def _request(brick, motors):
    # ev3_dc 0.9.10.2 encodes GVX offsets up to 127 safely. Use two packets.
    p = Program()
    layout = MOTOR if motors else SENSOR
    for i in range(4):
        offset = i * layout.size
        port = 16 + i if motors else i
        p.emit(ev.opInput_Device, ev.GET_TYPEMODE, 0, port, ev.GVX(offset), ev.GVX(offset + 1))
        if motors:
            p.emit(ev.opOutput_Read, 0, i, ev.GVX(offset + 2), ev.LVX(0))
            p.emit(ev.opOutput_Get_Count, 0, i, ev.GVX(offset + 4))
        else:
            p.emit(ev.opInput_Test, 0, i, ev.GVX(offset + 2))
            # Firmware TYPE_KEEP=0, MODE_KEEP=-1. Encode the latter with LCX,
            # since ev3_dc.MODE_KEEP in 0.9.10.2 contains a different byte.
            p.emit(ev.opInput_ReadSI, 0, i, 0, -1, ev.GVX(offset + 4))
            p.emit(ev.opInput_Device, ev.GET_NAME, 0, i, 16, ev.GVX(offset + 8))
            p.emit(ev.opInput_Device, ev.GET_SYMBOL, 0, i, 8, ev.GVX(offset + 24))
    ops, _ = p.instructions()
    size = layout.size * 4
    data = brick.send_direct_cmd(ops, local_mem=4 if motors else 0, global_mem=size,
                                 sync_mode=ev.SYNC)
    if not isinstance(data, bytes) or len(data) != size:
        raise OSError("incomplete port readings")
    return layout.iter_unpack(data)


def _text(data):
    text = data.partition(b"\0")[0].decode("ascii", errors="replace").strip()
    return "".join(c if c.isprintable() else "?" for c in text)


def _reading(kind, mode, busy, value, symbol):
    if busy or not math.isfinite(value):
        return "Waiting for data"
    if kind in (ev.EV3_TOUCH, ev.NXT_TOUCH) and mode == 0:
        return "Pressed" if value >= 0.5 else "Released"
    if kind == ev.EV3_COLOR and mode == 2 and value.is_integer() and 0 <= value < len(COLORS):
        return COLORS[int(value)]
    unit = _text(symbol)
    unit = {"_": "", "pct": "%", "c": "C", "f": "F"}.get(unit, unit)
    return f"{value:.5g} {unit}".strip()


def snapshot(brick, model=None):
    """Read current types on every poll, including freshly attached devices."""
    lines = [f"{brick.name}  |  firmware {brick.system.fw_version}  |  "
             f"battery {brick.battery.percentage}%", "Motors"]
    connected = {}
    for port, (kind, mode, speed, count) in zip("ABCD", _request(brick, True)):
        connected[port] = kind
        name = DEVICES.get(kind, f"Type {kind}")
        reading = ""
        if kind in (ev.EV3_LARGE_MOTOR, ev.EV3_MEDIUM_MOTOR):
            reading = f"{speed:+d}%   {count} deg"
        lines.append(f"  {port}  {name:<17} {reading}".rstrip())
    lines.append("Sensors (current mode, first value)")
    for port, (kind, mode, busy, value, label, symbol) in enumerate(_request(brick, False), 1):
        connected[str(port)] = kind
        name = DEVICES.get(kind, f"Type {kind}")
        reading = ""
        if kind < 125:
            reading = f"{_reading(kind, mode, busy, value, symbol):<18} mode {mode} {_text(label)}"
        lines.append(f"  {port}  {name:<17} {reading}".rstrip())
    if model is not None and not model.wiring:
        lines.append(f"{model.name} uses brick buttons only. No external devices to compare.")
    elif model is not None:
        issues = model.mismatches(connected)
        lines.append(f"{model.name} device types")
        lines.extend(issues or ["Expected types present. Check orientation and calibration separately."])
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("brick", type=brick_id, nargs="?", help="brick ID (prompt if omitted)")
    parser.add_argument("--usb", action="store_true", help="use USB instead of Bluetooth")
    parser.add_argument("--watch", action="store_true", help="refresh every second until Ctrl+C")
    parser.add_argument("--model", metavar="NAME", choices=PROFILES,
                        help="compare device types with a build or lesson from python -m examples")
    args = parser.parse_args()
    try:
        host = args.brick or brick_id(input("Brick Info ID: ").strip())
        socket.setdefaulttimeout(5)
        with ev.EV3(protocol=ev.USB if args.usb else ev.BLUETOOTH, host=host) as brick:
            while True:
                print(snapshot(brick, PROFILES.get(args.model)), flush=True)
                if not args.watch:
                    return
                time.sleep(1)
                print()
    except KeyboardInterrupt:
        return
    except (argparse.ArgumentTypeError, EOFError, NoEV3, NoBackendError, DirCmdError,
            OSError, RuntimeError, struct.error) as error:
        parser.exit(1, f"Could not inspect the EV3. {error}\n")


if __name__ == "__main__":
    main()
