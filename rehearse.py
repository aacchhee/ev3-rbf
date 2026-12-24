"""Rehearse the sound-only sensor lessons offline. No EV3 or port access."""

import argparse
from dataclasses import dataclass
from hashlib import sha256
from itertools import chain, repeat

import ev3_dc as ev

from lesson import EXAMPLES
from outcomes import GLOBAL_BYTES, MAGIC, Result
from vm_trace import trace


@dataclass(frozen=True)
class Playback:
    tones: tuple[tuple[int, int], ...]  # (Hz, ms) in playback order
    wait_ms: int
    outcome: str

    def __str__(self):
        pitches = " ".join(str(hz) for hz, _ in self.tones) + " Hz"
        durations = " ".join(str(ms) for _, ms in self.tones) + " ms"
        wait = f"wait {self.wait_ms} ms"
        return f"{pitches:<16} {durations:<16} {wait:<14} {self.outcome}"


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
    tones = tuple((e[2], e[3]) for e in events if e[0] == "tone")
    wait_ms = sum(e[1] for e in events if e[0] == "wait")
    messages = [e[1] for e in events if e[0] == "text"]
    outcome = Result(code)
    if outcome == Result.DONE:
        if messages or fault_port:
            raise RuntimeError("unexpected fault on success")
        return Playback(tones, wait_ms, "Completed")
    if fault_port != port or messages != [outcome.message(port)]:
        raise RuntimeError("screen and result disagree")
    return Playback(tones, wait_ms, f"Step {step}. {messages[0]}")


# Independent expectations from tests/reference/*.lms. Wait totals include
# 100 ms per sensor poll and the final 800 ms success or 2000 ms fault display.
# Buttons reads immediately, waits 100 ms per retry and 500 ms after each note.
CASES = {
    "buttons": [
        ("EV3 levels 0, 100, 0", [0, 100, 0], {},
         Playback(((440, 150), (880, 150), (440, 150)), 2300, "Completed")),
        ("EV3 busy, then 0, 100, 0", [100, 0, 100, 0], {"settling": [1, 0]},
         Playback(((440, 150), (880, 150), (440, 150)), 2400, "Completed")),
        ("NXT levels 49, 50, 100", [49, 50, 100], {"kind": ev.NXT_TOUCH},
         Playback(((440, 150), (880, 150), (880, 150)), 2300, "Completed")),
        ("Port 1 empty", [0], {"kind": 126},
         Playback(((262, 400),), 2000, "Step 2. No touch on port 1")),
    ],
    "touch": [
        ("EV3 release then press", [0, 100], {},
         Playback(((440, 150), (880, 400)), 1000, "Completed")),
        ("NXT held, release, press", [100, 0, 100], {"kind": ev.NXT_TOUCH},
         Playback(((440, 150), (880, 400)), 1100, "Completed")),
        ("Held throughout", [100], {},
         Playback(((440, 150), (262, 400)), 7000, "Step 2. Touch timeout on 1")),
        ("Released throughout", [0], {},
         Playback(((440, 150), (262, 400)), 7000, "Step 2. Touch timeout on 1")),
        ("Wrong device", [0], {"kind": ev.EV3_COLOR},
         Playback(((440, 150), (262, 400)), 2100, "Step 2. No touch on port 1")),
        ("Unplug after release", [0], {"kind": [ev.EV3_TOUCH, 126]},
         Playback(((440, 150), (262, 400)), 2200, "Step 2. No touch on port 1")),
    ],
    "light": [
        ("Bright to dark", [80, 35, 34], {},
         Playback(((440, 150), (880, 400)), 1100, "Completed")),
        ("Exactly 35%", [35], {},
         Playback(((440, 150), (262, 400)), 7000, "Step 2. Light timeout on 3")),
        ("Switching mode, then busy", [0, 0, 60], {"modes": [2, 0], "settling": [1, 0]},
         Playback(((440, 150), (262, 400)), 7000, "Step 2. Light timeout on 3")),
        ("No valid sample", [-128], {},
         Playback(((440, 150), (262, 400)), 7000, "Step 2. Light timeout on 3")),
        ("Port 3 empty", [0], {"kind": 126},
         Playback(((440, 150), (262, 400)), 2100, "Step 2. No color on port 3")),
    ],
}


def show(label, result):
    print(f"  {label:<28} {result}")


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
        for label, values, options, expected in CASES[name]:
            result = play(name, image, values, **options)
            show(label, result)
            if result != expected:
                parser.exit(1, f"{name} / {label} differed from the expected result\n"
                               f"  Expected {expected}\n  Actual   {result}\n")
    if not args.samples:
        print("\nAll selected cases matched, including expected faults.")


if __name__ == "__main__":
    main()
