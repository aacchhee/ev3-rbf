"""Verify the specific jaw-to-fork separation from the complete LDraw meshes."""

from argparse import ArgumentParser
from pathlib import Path
import sys

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1]))
from connections import Library, model, placed


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("library", type=Path, help="Official LDraw library ZIP")
    library = Library(parser.parse_args().library)
    rows = model(library, HERE / "model.ldr")

    def extent(number, step, name):
        stage, part, transform = rows[number - 1]
        assert (stage, part) == (step, name), (number, stage, part)
        vertices = placed(library.triangles(part), transform)
        # A triangle attains both extrema on its vertices. Include subfiles.
        x = vertices[..., 0]
        return x.min(), x.max()

    pads = [extent(i, 14, "45590.dat") for i in range(135, 139)]
    fork = extent(175, 17, "32526.dat")
    assert all(np.allclose(pair, (-120, -100), rtol=0, atol=1e-5) for pair in pads)
    assert np.allclose(fork, (-90, -70), rtol=0, atol=1e-5)
    gap = fork[0] - max(right for _, right in pads)
    assert gap >= 10 - 1e-5
    # Spinning the jaw and lifting the fork about their X axes preserve X.
    # This does not cover moving the support sideways or bending the pads.
    print(f"Jaw pads #135-138 and fork #175: {gap:g} LDU axial clearance")


if __name__ == "__main__":
    main()
