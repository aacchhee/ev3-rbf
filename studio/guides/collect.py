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


def sequences():
    # Numbered image links from the three designers' public walkthroughs.
    robotsquare = "https://robotsquare.com/wp-content/uploads/"
    return {
        "domabot": [f"https://damienkee.com/img/storage/domabot/web_domabot{n}.jpg"
                    for n in range(1, 20)],
        "balanc3r": [robotsquare + f"2014/06/BALANC3R_{n:02d}{'b' if n in (19, 21) else ''}.jpg"
                     for n in range(1, 22)],
        "explor3r": [robotsquare + f"2015/10/LEGOMINDSTORMSEV3DiscoveryBook-{part}.jpg"
                     for part in ["EXPLOR3R-BOM", *(f"p{n}" for n in (*range(11, 20), 63, 64, 65, 76))]],
    }


def fetch(url, path, signature, accept):
    request = Request(url, headers={"User-Agent": "BrickStudio/1.0 (offline guide reader)",
                                    "Accept": accept})
    with urlopen(request, timeout=60) as response, tempfile.TemporaryFile() as tmp:
        copyfileobj(response, tmp)
        tmp.seek(0)
        if tmp.read(len(signature)) != signature:
            raise ValueError(f"Unexpected format at {url}")
        tmp.seek(0)
        with path.open("xb") as dest:
            copyfileobj(tmp, dest)


def input_path(source, key, url, download):
    if source.is_dir() and any(p.suffix.lower() in {".jpg", ".jpeg", ".webp", ".png"}
                               for p in source.iterdir()):
        return source
    pdf = source.with_suffix(".pdf")
    if pdf.exists():
        return pdf
    if not download:
        return None
    try:
        if url:
            pdf.parent.mkdir(exist_ok=True, parents=True)
            fetch(url, pdf, b"%PDF-", "application/pdf")
            return pdf
        if key in sequences() and not source.exists():
            source.parent.mkdir(exist_ok=True, parents=True)
            # A partial sequence must never appear to be complete.
            with tempfile.TemporaryDirectory(dir=source.parent) as tmp:
                stage = Path(tmp) / "pages"
                stage.mkdir()
                for index, image in enumerate(sequences()[key], 1):
                    fetch(image, stage / f"{index:03d}.jpg", b"\xff\xd8", "image/jpeg,image/*;q=0.9")
                stage.rename(source)
            return source
    except (URLError, ValueError, TimeoutError) as exc:
        print(f"Skipped {key} ({exc})", flush=True)
    return None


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
            source = input_path(folder / key, key, url, download)
            if source is None:
                continue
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
                        help="Also collect public PDFs and pictures you have permission to use")
    args = parser.parse_args()
    collect(args.output, args.folder, args.download, args.ids)
