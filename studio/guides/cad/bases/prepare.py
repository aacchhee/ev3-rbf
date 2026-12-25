"""Collect only the pinned LDraw geometry required by the local detail views."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from prepare import geometry

if __name__ == "__main__":
    geometry({"64179", "6536", "43093", "32184", "2780", "41678", "32291",
              "4519", "32034", "32073", "42003", "32524", "32009", "60485",
              "41239", "6558", "32140", "32525", "32316", "32523"}, prefix="bases-")
