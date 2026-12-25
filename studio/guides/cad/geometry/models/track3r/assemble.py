"""Make the independent TRACK3R spinner study from the common chassis."""
from pathlib import Path

root = Path(__file__).parent
base = (root.parent / "tracked-base/chassis.ldr").read_text().splitlines()
kit = (root / "spinner.ldr").read_text().splitlines()
lines = [
    "0 TRACK3R with spinner - 31313-1",
    "0 Name: model.ldr", *base[2:5],
    "0 // Flat adaptation. No stickers, cables or handset. Steps by ev3-rbf contributors.",
    *base[6:], "0 STEP", *kit[6:],
]
(root / "model.ldr").write_text("\n".join(lines)+"\n", encoding="ascii", newline="\n")
