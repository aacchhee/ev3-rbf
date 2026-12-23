"""Build standalone programs for the stock EV3 firmware, entirely offline."""

from pathlib import Path

import ev3_dc as ev

from rbf import Program


OUTPUT = Path(__file__).resolve().parent / "programs"


def chime() -> bytes:
    """No peripherals needed. Python unrolls this loop at build time."""
    p = Program()
    for hz, ms in [(440, 150), (554, 150), (659, 350)]:
        p.tone(hz, ms)
    return p.compile()


def drive_2s(speed: int = 25) -> bytes:
    """Drive straight on B+C, timing the entire movement on the brick."""
    if not isinstance(speed, int) or not 1 <= abs(speed) <= 100:
        raise ValueError("speed must be a nonzero integer from -100 to 100")
    p = Program()
    device, mode = p.local(), p.local()
    left, right = ev.PORT_B, ev.PORT_C
    for port in (left, right):
        # The GET_TYPEMODE addresses for B and C are 17 and 18 respectively.
        p.emit(ev.opInput_Device, ev.GET_TYPEMODE, 0, ev.port_motor_input(port), device, mode)
        p.jump(ev.opJr_Lt8, "missing", device, ev.EV3_LARGE_MOTOR)
        p.jump(ev.opJr_Gt8, "missing", device, ev.EV3_MEDIUM_MOTOR)

    # Layer 0, motor mask, speed %, steering 0, duration in ms, brake enabled.
    motors = left | right
    p.emit(ev.opOutput_Time_Sync, 0, motors, speed, 0, 2000, 1)
    p.emit(ev.opOutput_Ready, 0, motors)
    p.jump(ev.opJr, "end")
    p.label("missing")
    p.tone(262, 400)
    p.label("end")
    return p.compile()


def touch_turn() -> bytes:
    """One turn on B after a fresh EV3 touch on input 1. All decisions run locally."""
    p = Program()
    ticks = p.local()
    device = p.local()
    mode = p.local()
    reading = p.local()
    armed = p.local()
    busy = p.local()

    p.tone(440, 150)
    p.emit(ev.opMove8_8, 100, ticks)
    p.emit(ev.opMove8_8, 0, armed)

    # Require a release followed by a press. A missing or different sensor
    # must never start the motor. Mode 0 of the EV3 touch sensor reads 0..100%.
    p.label("poll")
    p.wait(100)
    p.emit(ev.opInput_Device, ev.GET_TYPEMODE, 0, ev.PORT_1, device, mode)
    p.jump(ev.opJr_Neq8, "error", device, ev.EV3_TOUCH)
    p.emit(ev.opInput_Read, 0, ev.PORT_1, 0, 0, reading)
    p.jump(ev.opJr_Lt8, "next", reading, 0)  # DATA8_NAN during mode changes
    p.jump(ev.opJr_Gteq8, "pressed", reading, 50)
    p.emit(ev.opMove8_8, 1, armed)
    p.jump(ev.opJr, "next")
    p.label("pressed")
    p.jump(ev.opJr_True, "turn", armed)
    p.label("next")
    p.emit(ev.opSub8, ticks, 1, ticks)
    p.jump(ev.opJr_Gt8, "poll", ticks, 0)
    p.jump(ev.opJr, "error")

    p.label("turn")
    # Device queries use a sensor address (17). Output commands use a mask (2).
    p.emit(ev.opInput_Device, ev.GET_TYPEMODE, 0, ev.PORT_B_SENSOR, device, mode)
    p.jump(ev.opJr_Eq8, "start", device, ev.EV3_LARGE_MOTOR)
    p.jump(ev.opJr_Neq8, "error", device, ev.EV3_MEDIUM_MOTOR)
    p.label("start")
    p.emit(ev.opOutput_Step_Speed, 0, ev.PORT_B, 25, 0, 360, 0, 1)

    # Poll instead of blocking forever in OUTPUT_READY if the shaft is jammed.
    p.emit(ev.opMove8_8, 40, ticks)
    p.label("moving")
    p.wait(100)
    p.emit(ev.opOutput_Test, 0, ev.PORT_B, busy)
    p.jump(ev.opJr_False, "done", busy)
    p.emit(ev.opSub8, ticks, 1, ticks)
    p.jump(ev.opJr_Gt8, "moving", ticks, 0)
    p.emit(ev.opOutput_Stop, 0, ev.PORT_B, 0)
    p.label("error")
    p.tone(262, 400)
    p.jump(ev.opJr, "end")
    p.label("done")
    p.tone(880, 200)
    p.label("end")
    return p.compile()


EXAMPLES = {"Chime": chime, "Drive2s": drive_2s, "TouchTurn": touch_turn}


if __name__ == "__main__":
    OUTPUT.mkdir(exist_ok=True)
    for name, make_image in EXAMPLES.items():
        path = OUTPUT / f"{name}.rbf"
        data = make_image()
        path.write_bytes(data)
        print(f"{path.name}: {len(data)} bytes")
