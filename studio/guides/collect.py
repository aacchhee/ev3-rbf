"""Prepare a private offline picture book. No downloads unless explicitly requested."""

import argparse
from contextlib import closing
import json
from pathlib import Path
from shutil import copyfileobj
import struct
import tempfile
from urllib.error import URLError
from urllib.request import Request, urlopen

HERE = Path(__file__).resolve().parent
MAGIC = b"EV3BOOK1"


def publications():
    for entry in json.loads((HERE / "catalogue.json").read_text(encoding="utf-8")):
        key = entry["id"]
        yield key, entry["url"] if entry["kind"] == "pages" else None
        for name, url in entry.get("modules", {}).items():
            yield key + "/" + name, url


def pictures(source):
    from PIL import Image
    if source.is_dir():
        for path in sorted(source.iterdir()):
            if path.suffix.lower() in {".png", ".jpg", ".jpeg", ".webp"}:
                with Image.open(path) as image:
                    yield image.convert("RGB")
        return
    import pypdfium2 as pdfium
    with pdfium.PdfDocument(source) as doc:
        for page in doc:
            with closing(page):
                scale = 1600 / max(page.get_size())
                with closing(page.render(scale=scale)) as bitmap:
                    yield bitmap.to_pil().convert("RGB")


def collect(out, folder, download, keys):
    sources = dict(publications())
    unknown = set(keys) - sources.keys()
    if unknown:
        raise ValueError(f"Unknown guide IDs {sorted(unknown)}")
    pages = {}
    # Keep one picture in memory at a time. The reader only loads the current page.
    with tempfile.TemporaryFile() as images:
        for key, url in sources.items():
            if keys and key.split("/")[0] not in keys and key not in keys:
                continue
            source = folder / key
            pdf = source.with_suffix(".pdf")
            if not source.is_dir() or not any(p.suffix.lower() in {".jpg", ".jpeg", ".webp", ".png"}
                                              for p in source.iterdir()):
                if not pdf.exists() and download and url:
                    pdf.parent.mkdir(exist_ok=True, parents=True)
                    request = Request(url, headers={"User-Agent": "BrickStudio/1.0 (offline guide reader)"})
                    try:
                        response = urlopen(request, timeout=60)
                    except URLError as exc:
                        print(f"Skipped {key} ({exc})", flush=True)
                        continue
                    with response, tempfile.TemporaryFile() as tmp:
                        copyfileobj(response, tmp)
                        tmp.seek(0)
                        if tmp.read(5) != b"%PDF-":
                            print(f"Skipped {key} (expected PDF)", flush=True)
                            continue
                        tmp.seek(0)
                        with pdf.open("xb") as dest:
                            copyfileobj(tmp, dest)
                if not pdf.exists():
                    continue
                source = pdf
            lengths = []
            for image in pictures(source):
                image.thumbnail((1600, 1600))
                offset = images.tell()
                image.save(images, format="WEBP", quality=86, method=3)
                lengths.append(images.tell() - offset)
            if not lengths:
                raise ValueError(f"No pages found in {source}")
            pages[key] = lengths
            print(key, len(lengths), sum(lengths), flush=True)
        if not pages:
            raise ValueError("No matching pictures or manuals")
        out.parent.mkdir(exist_ok=True, parents=True)
        index = json.dumps(pages).encode("ascii")
        with out.open("xb") as dest:
            dest.write(MAGIC + struct.pack("<I", len(index)) + index)
            images.seek(0)
            copyfileobj(images, dest)
    print(f"{len(pages)} guides, {sum(map(len, pages.values()))} pages, {out.stat().st_size} bytes")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    parser.add_argument("ids", nargs="*", help="Guide IDs, default all. Modules follow their base.")
    parser.add_argument("--folder", type=Path, default=Path("build/manuals"))
    parser.add_argument("--download", action="store_true",
                        help="Also collect public PDFs you have permission to use")
    args = parser.parse_args()
    collect(args.output, args.folder, args.download, args.ids)
