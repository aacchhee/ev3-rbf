"""Build the GitHub Pages site from the shared Studio bundle and CTM Assessment."""

from hashlib import sha256
from importlib.metadata import distribution
from io import BytesIO
import json
import os
import re
from pathlib import Path
import shutil
from urllib.request import urlopen
from zipfile import ZipFile, ZIP_DEFLATED

from quarto_build import BUILD, ROOT, SOURCE, render

PROJECT = BUILD / "quarto"
SITE = PROJECT / "_site"
CTM = "https://erasmus-ctm.github.io/ctm-assessment/ctm-assessment.zip"


def setup():
    render(PROJECT, SOURCE, ("index.qmd", "_quarto.yml", "classroom.css", "boot.js"))
    shutil.copyfile(ROOT / "LICENSE", SITE / "GPL-3.0.txt")
    revision = os.getenv("GITHUB_SHA")
    if revision and re.fullmatch(r"[0-9a-f]{40}", revision):
        page = SITE / "index.html"
        link = "https://github.com/aacchhee/ev3-rbf"
        html = page.read_text(encoding="utf8").replace(f'href="{link}"', f'href="{link}/tree/{revision}"')
        page.write_text(html, encoding="utf8")


def compiler(folder):
    """Ship the pinned encoding and filesystem sources. No USB or audio dependencies."""
    package = distribution("ev3_dc")
    if package.version != "0.9.10.2":
        raise ValueError("Check the ev3_dc transport before changing the version")
    generated = ROOT / "android" / "generated"
    if not (generated / "studio" / "api.py").is_file():
        raise RuntimeError("Run npm --prefix studio run build first")
    with ZipFile(folder / "compiler.zip", "w", compression=ZIP_DEFLATED) as output:
        for path in sorted(generated.rglob("*.py")):
            output.write(path, path.relative_to(generated).as_posix())
        output.writestr("ev3_dc/__init__.py",
                        "from .constants import *\nfrom .functions import LCX, LCS, LVX, GVX, port_motor_input\n"
                        "from .ev3 import EV3\nfrom .file import FileSystem\n")
        for name in ("constants", "exceptions", "functions", "ev3", "file"):
            relative = f"ev3_dc/{name}.py"
            code = package.locate_file(relative).read_text(encoding="utf8")
            if name == "ev3":
                if code.count("    import usb.util") != 1:
                    raise ValueError("Unexpected USB import")
                code = code.replace("    import usb.util", "    usb = None  # Brick Studio web build, no USB")
            output.writestr(relative, code)
        output.writestr("ev3_dc/LICENSE", package.read_text("LICENSE"))
        notice = ("ev3_dc 0.9.10.2, Christoph Gaukel. GPL-3.0-or-later.\n"
                  "Brick Studio uses a reduced __init__.py and omits USB loading in ev3.py.\n")
        output.writestr("ev3_dc/NOTICE", notice)
        (SITE / "ev3-dc-notice.txt").write_text(notice + "\n" + package.read_text("LICENSE"), encoding="utf8")


def web_editor():
    editor = SITE / "editor"
    shutil.copytree(ROOT / "studio/dist/editor", editor, dirs_exist_ok=True)
    for name in ("worker.js", "serial.js", "browser.js"):
        shutil.copyfile(SOURCE / name, editor / name)
    path = editor / "index.html"
    body = path.read_text(encoding="utf-8")
    body = body.replace(
        '<script defer src="editor.js">',
        '<script defer src="serial.js"></script><script defer src="browser.js"></script>'
        '<script defer src="editor.js">')
    path.write_text(body, encoding="utf-8")
    compiler(editor)


def vendor():
    modules = SOURCE / "node_modules"
    runtime = SITE / "runtime/full"
    runtime.mkdir(exist_ok=True, parents=True)
    for name in ("pyodide.js", "pyodide.mjs", "pyodide.asm.js", "pyodide.asm.wasm", "pyodide-lock.json", "python_stdlib.zip"):
        shutil.copyfile(modules / "pyodide" / name, runtime / name)


def vendor_ctm():
    with urlopen(CTM, timeout=90) as response:
        archive = response.read()
    with ZipFile(BytesIO(archive)) as bundle:
        libs = "_extensions/ctm-libs/"
        assets = {
            "coi-serviceworker.js": libs + "runtime/coi-serviceworker.js",
            "coi-MIT.txt": libs + "LICENSES/coi-serviceworker-MIT.txt",
            "ctm-LICENSE.txt": "LICENSE",
            "ctm-sources.json": "resolved-repos.json",
        }
        for name, source in assets.items():
            (SITE / name).write_bytes(bundle.read(source))
    print(f"CTM Assessment archive SHA-256: {sha256(archive).hexdigest()}")


def offline():
    # CTM registers one same-origin worker for isolation. Keep its page bootstrap
    # and serve that same scope from one versioned, completely installed cache.
    target = SITE / "coi-serviceworker.js"
    sw = target.read_text(encoding="utf8")
    marker = 'if (typeof window === "undefined") {'
    if sw.count(marker) != 1 or sw.count("fetch(request).then(resp =>") != 1:
        raise ValueError("Check the CTM worker before changing the offline build")
    editor = SITE / "editor"
    illustrations = editor / "illustrations"
    legacy = illustrations / "ev3lessons"
    guide_source = ROOT / "studio/guides"
    rebuilt = set(json.loads((guide_source / "cad/models.json").read_text(encoding="utf-8")))
    rebuilt.update(json.loads((guide_source / "cad/pages.json").read_text(encoding="utf-8")))
    rebuilt.update(p.stem.removesuffix("-reference") for p in (illustrations / "assemblies").glob("*-reference.png"))
    cards = json.loads((guide_source / "card-pages.json").read_text(encoding="utf-8"))
    thumbnails = {legacy / model / f"{page}.webp" for model, (page, *_) in cards.items()}
    resources = [p.relative_to(editor).as_posix() for p in sorted(illustrations.rglob("*"))
                 if p.is_file() and (p.suffix in {".png", ".webp"})
                 # Our own models are saved one by one, only their covers come along here.
                 and ("own" not in p.relative_to(illustrations).parts or p.stem == "cover")
                 and (not p.is_relative_to(legacy) or p in thumbnails
                      or p.relative_to(legacy).parts[0] in rebuilt)]
    (editor / "guide-resources.json").write_text(json.dumps(resources), encoding="utf-8")
    assets = sorted(f for f in SITE.rglob("*") if f.is_file() and f != target)
    version = sha256(sw.encode())
    for asset in assets:
        version.update(asset.relative_to(SITE).as_posix().encode())
        version.update(asset.read_bytes())
    worker = (SOURCE / "offline.js").read_text(encoding="utf8")
    version.update(worker.encode())
    # Optional pictures cannot block the editor's installation or serial setup.
    assets = [s for s in assets if not s.is_relative_to(illustrations)]
    config = "const files=" + json.dumps([s.relative_to(SITE).as_posix() for s in assets]) + ";\n"
    config += "const revision=" + json.dumps(version.hexdigest()[:16]) + ";\n"
    sw = sw.replace(marker, marker + "\n" + config + worker)
    sw = sw.replace("fetch(request).then(resp =>", "localAsset(request).then(resp =>")
    target.write_text(sw, encoding="utf8")
    print(f"Classroom cache: {len(assets)} files, {sum(f.stat().st_size for f in assets)} bytes")


if __name__ == "__main__":
    setup()
    web_editor()
    vendor()
    vendor_ctm()
    offline()
