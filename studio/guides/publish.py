"""Expand a trusted local picture pack into one independently usable static guide."""

from argparse import ArgumentParser
import json
from pathlib import Path
import shutil
import struct

from .collect import MAGIC, HERE, publications


def publish(book, target, reader):
    # Never take output paths or markup from an imported pack.
    allowed = dict(publications())
    counts = {}
    with book.open("rb") as stream:
        if stream.read(8) != MAGIC:
            raise ValueError("Expected an EV3 picture pack")
        length, = struct.unpack("<I", stream.read(4))
        if length > 999_988:
            raise ValueError("Unexpected index size")
        sections = json.loads(stream.read(length))
        for key, sizes in sections.items():
            if key not in allowed or not isinstance(sizes, list) or not 1 <= len(sizes) <= 2000:
                raise ValueError("Unknown build or invalid section")
            folder = target / "pictures" / key
            folder.mkdir(exist_ok=True, parents=True)
            for page, size in enumerate(sizes, 1):
                if type(size) is not int or not 12 <= size <= 10_000_000:
                    raise ValueError("Invalid picture size")
                data = stream.read(size)
                if len(data) != size or data[:4] != b"RIFF" or data[8:12] != b"WEBP":
                    raise ValueError(f"Bad page {page} in {key}")
                (folder / f"{page}.webp").write_bytes(data)
            counts[key] = len(sizes)
        if stream.read(1) or not counts:
            raise ValueError("Unexpected data")
    art = reader.with_name("illustrations")
    if art.is_dir():
        shutil.copytree(art, target / "illustrations", dirs_exist_ok=True)
    html = reader.read_text(encoding="utf-8")
    data = "const includedPages=" + json.dumps(counts) + ";"
    html = html.replace("<script>", "<script>" + data, 1)
    (target / "build.html").write_text(html, encoding="utf-8")
    print(f"{len(counts)} sections, {sum(counts.values())} pages in {target / 'build.html'}")


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("book", type=Path)
    parser.add_argument("target", type=Path)
    args = parser.parse_args()
    publish(args.book, args.target, HERE.parent / "dist/editor/build.html")
