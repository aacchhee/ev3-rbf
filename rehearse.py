"""Rehearse the sound-only sensor lessons offline. No EV3 or port access."""

import argparse
from hashlib import sha256
from itertools import chain, repeat

import ev3_dc as ev

from lesson import EXAMPLES
from outcomes import GLOBAL_BYTES, MAGIC, Result
from vm_trace import trace


def play(name, image, samples, *, kind=None, modes=(), settling=()):
    """Read one value per INPUT_READ. The last value is held until the lesson ends."""
    if not samples or any(type(v) is not int or v not in range(-128, 128) for v in samples):
        raise ValueError("supply one or more signed byte readings")
    port = 3 if name == "light" else 1
    if kind is None:
        kind = ev.EV3_COLOR if name == "light" else ev.EV3_TOUCH
    reply = bytearray(GLOBAL_BYTES)
    events = trace(image, sensor_port=port, sensor=kind, mask=0, reply=reply,
                   samples=chain(samples, repeat(samples[-1])), modes=modes, settling=settling)
    signature, step, fault_port, code = reply
    if signature != MAGIC or code == Result.ACTIVE:
        raise RuntimeError("missing terminal result")
    if any(event[0] not in ("wait", "tone", "text") for event in events):
        raise RuntimeError("unexpected motor command in a sound-only lesson")
    tones = tuple(e[2] for e in events if e[0] == "tone")
    messages = [e[1] for e in events if e[0] == "text"]
    outcome = Result(code)
    if outcome == Result.DONE:
        if messages or fault_port:
            raise RuntimeError("unexpected fault on success")
        return tones, "Completed"
    if fault_port != port or messages != [outcome.message(port)]:
        raise RuntimeError("screen and result disagree")
    return tones, f"Step {step}. {messages[0]}"


# Expected tones and messages are independent of the VM trace.
CASES = {
    "buttons": [
        ("EV3 levels 0, 100, 0", [0, 100, 0], {}, (440, 880, 440), "Completed"),
        ("NXT levels 49, 50, 100", [49, 50, 100], {"kind": ev.NXT_TOUCH},
         (440, 880, 880), "Completed"),
        ("Port 1 empty", [0], {"kind": 126}, (262,), "Step 2. No touch on port 1"),
    ],
    "touch": [
        ("EV3 release then press", [0, 100], {}, (440, 880), "Completed"),
        ("NXT held, release, press", [100, 0, 100], {"kind": ev.NXT_TOUCH},
         (440, 880), "Completed"),
        ("Held throughout", [100], {}, (440, 262), "Step 2. Touch timeout on 1"),
        ("Released throughout", [0], {}, (440, 262), "Step 2. Touch timeout on 1"),
        ("Wrong device", [0], {"kind": ev.EV3_COLOR}, (440, 262), "Step 2. No touch on port 1"),
        ("Unplug after release", [0], {"kind": [ev.EV3_TOUCH, 126]},
         (440, 262), "Step 2. No touch on port 1"),
    ],
    "light": [
        ("Bright to dark", [80, 35, 34], {}, (440, 880), "Completed"),
        ("Exactly 35%", [35], {}, (440, 262), "Step 2. Light timeout on 3"),
        ("Switching mode, then busy", [0, 0, 60], {"modes": [2, 0], "settling": [1, 0]},
         (440, 262), "Step 2. Light timeout on 3"),
        ("No valid sample", [-128], {}, (440, 262), "Step 2. Light timeout on 3"),
        ("Port 3 empty", [0], {"kind": 126}, (440, 262), "Step 2. No color on port 3"),
    ],
}


def show(label, result):
    tones, outcome = result
    notes = " ".join(map(str, tones)) + " Hz"
    print(f"  {label:<28} {notes:<18} {outcome}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("lesson", nargs="?", choices=EXAMPLES, help="default is all three")
    parser.add_argument("--samples", type=int, nargs="+", metavar="PCT",
                        help="readings from 0 to 100, one per read, holding the final value")
    parser.add_argument("--nxt", action="store_true", help="use NXT touch with custom samples")
    args = parser.parse_args()
    if args.samples and (not args.lesson or any(x not in range(101) for x in args.samples)):
        parser.error("choose a lesson and provide readings from 0 to 100")
    if args.nxt and (not args.samples or args.lesson == "light"):
        parser.error("--nxt needs buttons or touch with --samples")

    print("OFFLINE   Simulated inputs and expected sounds. No brick connected by this tool.")
    for name in ([args.lesson] if args.lesson else EXAMPLES):
        image = EXAMPLES[name]().compile()
        print(f"\n{name}   {len(image)} bytes   SHA256 {sha256(image).hexdigest()}")
        if args.samples:
            kind = ev.NXT_TOUCH if args.nxt else None
            show("Custom (last value held)", play(name, image, args.samples, kind=kind))
            continue
        for label, values, options, notes, outcome in CASES[name]:
            result = play(name, image, values, **options)
            show(label, result)
            if result != (notes, outcome):
                parser.exit(1, f"{name} / {label} differed from the expected result\n")
    if not args.samples:
        print("\nAll selected cases matched, including expected faults.")


if __name__ == "__main__":
    main()
