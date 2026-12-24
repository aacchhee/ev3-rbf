"""Fetch the latest lesson log as CSV, or try the same decoder without a brick."""

import argparse
import csv
from dataclasses import dataclass
from html import escape
from pathlib import Path
import socket
import struct
import sys

import ev3_dc as ev
from ev3_dc.exceptions import DirCmdError, NoEV3, SysCmdError
from usb.core import NoBackendError

from recording import LOG_PATH, MAX_ROWS, PREFIX
from runner import wait_idle
from upload import brick_id


@dataclass(frozen=True)
class Readings:
    columns: tuple[str, ...]
    rows: tuple[tuple[int, ...], ...]
    complete: bool

    def write_csv(self, stream):
        writer = csv.writer(stream, lineterminator="\n")
        writer.writerow(self.columns)
        writer.writerows(self.rows)

    def to_csv(self, path):
        """Create a new file, leaving any previous experiment intact."""
        with Path(path).open("x", encoding="utf-8", newline="") as stream:
            self.write_csv(stream)

    def plot(self, path="experiment.svg", *, x="elapsed_ms", y):
        """Save one series as a self-contained SVG, with units from the column names."""
        if not self.rows or x not in self.columns or y not in self.columns:
            raise ValueError("choose two recorded columns from a nonempty log")
        xs, ys = ([row[self.columns.index(name)] for row in self.rows] for name in (x, y))

        def scale(values, start, length):
            lo, hi = min(values), max(values)
            return [start + length * ((v - lo) / (hi - lo) if hi > lo else 0.5) for v in values]

        coords = list(zip(scale(xs, 82, 510), scale(ys, 272, -208)))
        points = " ".join(f"{a:.2f},{b:.2f}" for a, b in coords)
        dots = "".join(f'<circle cx="{a:.2f}" cy="{b:.2f}" r="3"/>' for a, b in coords)
        title = escape(y) + (" (partial log)" if not self.complete else "")
        svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 640 340">
<rect width="640" height="340" fill="white"/>
<g font-family="sans-serif" font-size="15" fill="#1c3243">
<text x="82" y="32" font-size="20">{title}</text>
<text x="337" y="323" text-anchor="middle">{escape(x)}</text>
<text x="82" y="297">{min(xs)}</text><text x="592" y="297" text-anchor="end">{max(xs)}</text>
<text x="72" y="70" text-anchor="end">{max(ys)}</text>
<text x="72" y="276" text-anchor="end">{min(ys)}</text></g>
<path d="M82 64V272H592" stroke="#617589" fill="none"/>
<polyline points="{points}" fill="none" stroke="#006d70" stroke-width="2"/>
<g fill="#006d70">{dots}</g></svg>"""
        with Path(path).open("x", encoding="utf-8") as stream:
            stream.write(svg)
        return Path(path)


def decode(data: bytes) -> Readings:
    """Check the version, schema, exact length and closing marker before export."""
    header, separator, payload = data.partition(b"\n")
    if not separator or not header.startswith(PREFIX.encode("ascii")):
        raise ValueError("unrecognized sensor log")
    columns = tuple(header.decode("ascii").split(" ", 1)[1].split(","))
    if (not 2 <= len(columns) <= 7 or len(set(columns)) != len(columns)
            or any(not name.isidentifier() or len(name) > 32 for name in columns)):
        raise ValueError("invalid sensor log columns")
    if len(payload) < 5 or payload[-4:] not in (b"DONE", b"FAIL"):
        raise ValueError("incomplete sensor log, possibly interrupted")
    n = payload[0]
    if n > MAX_ROWS or len(payload) != 1 + 4 * n * len(columns) + 4:
        raise ValueError("invalid sensor log size")
    values = [struct.unpack_from(f"<{n}i", payload, 1 + i * n * 4)
              for i in range(len(columns))]
    if any(t < 0 for t in values[0]) or tuple(sorted(values[0])) != values[0]:
        raise ValueError("invalid sensor log timestamps")
    if any(abs(x) > 32767 for column in values[1:] for x in column):
        raise ValueError("invalid sensor log reading")
    return Readings(columns, tuple(zip(*values)), payload[-4:] == b"DONE")


def fetch(brick: ev.FileSystem) -> Readings:
    """Read one project file after a live or menu run. Leave the brick copy intact."""
    wait_idle(brick, ())
    folder, name = LOG_PATH.rsplit("/", 1)
    _, files = brick.list_dir(folder)
    size = next((size for filename, size, _ in files if filename == name), None)
    if size is None:
        raise FileNotFoundError("no Samples.bin found. Run a lesson containing robot.log first")
    if not 0 < size <= 4096:
        raise ValueError("empty or oversized sensor log")
    data = brick.read_file(LOG_PATH)
    if len(data) != size:
        raise ValueError("sensor log changed or transfer was incomplete")
    return decode(data)


def download_data(brick: ev.FileSystem) -> Readings:
    """Read the latest run with the same idle and integrity checks as the CLI."""
    return fetch(brick)


def simulate(example, samples):
    """Only generated instructions and in-memory files. Never open a connection."""
    from itertools import chain, repeat
    from lesson import LESSONS
    from vm_trace import trace

    files = {}
    trace(LESSONS[example]().compile(), sensor=ev.EV3_COLOR, sensor_port=3,
          samples=chain(samples, repeat(samples[-1])), files=files, busy_ticks=None)
    return decode(files[LOG_PATH])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    source = parser.add_mutually_exclusive_group(required=True)
    source.add_argument("--bluetooth", type=brick_id, metavar="ID")
    source.add_argument("--usb", action="store_true")
    source.add_argument("--demo", choices=("line", "readings"), help="simulate locally")
    parser.add_argument("--samples", type=int, nargs="+", help="demo light percentages")
    parser.add_argument("--out", type=Path, help="new CSV file, default is standard output")
    args = parser.parse_args()
    if args.samples and (not args.demo or not all(0 <= x <= 100 for x in args.samples)):
        parser.error("--samples needs --demo and values from 0 to 100")
    try:
        if args.demo:
            print("SIMULATED sensor readings and timing. No EV3 connection.", file=sys.stderr)
            result = simulate(args.demo, args.samples or [15, 30, 40, 55, 85, 65, 50, 40, 25, 40])
        else:
            socket.setdefaulttimeout(5)
            protocol = ev.USB if args.usb else ev.BLUETOOTH
            with ev.FileSystem(protocol=protocol, host=args.bluetooth) as brick:
                result = fetch(brick)
        if args.out:
            with args.out.open("x", newline="", encoding="utf-8") as stream:
                result.write_csv(stream)
            print(f"Saved {len(result.rows)} rows to {args.out}", file=sys.stderr)
        else:
            result.write_csv(sys.stdout)
        if not result.complete:
            parser.exit(2, "Partial log. The lesson reported a fault.\n")
    except (NoEV3, SysCmdError, DirCmdError, NoBackendError, OSError, RuntimeError,
            ValueError, struct.error, KeyboardInterrupt) as error:
        parser.exit(1, f"Readings: {error or 'interrupted'}\n")


if __name__ == "__main__":
    main()
