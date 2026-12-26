"""Extract the parts used for photo details from the pinned LDraw archive."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from prepare import geometry

if __name__ == "__main__":
    geometry(set("""
        2780 4519 6558 6587 6628 32005 32009 32013 32062 32123a 32140
        32184 32278 32293 32316 32523 32524 41239 42003 42610 43093
    """.split()), prefix="animals-")
