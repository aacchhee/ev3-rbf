"""Build a private static site from the shared Studio bundle and CTM Assessment."""

from hashlib import sha256
from importlib.metadata import distribution
import json
from pathlib import Path
import shutil
import subprocess
from urllib.request import urlopen
from zipfile import ZipFile, ZIP_DEFLATED

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "classroom"
BUILD = ROOT / "build"
PROJECT = BUILD / "quarto"
SITE = PROJECT / "_site"
CTM = "https://erasmus-ctm.github.io/ctm-assessment/ctm-assessment.zip"
CTM_SHA = "47c37300ea7021cc17c7f79947eb13501f02e4b184ffd407a4528c33096edfed"


def setup():
    PROJECT.mkdir(exist_ok=True, parents=True)
    archive = BUILD / "ctm-assessment.zip"
    if not archive.exists():
        with urlopen(CTM, timeout=90) as response:
            data = response.read()
        if sha256(data).hexdigest() != CTM_SHA:
            raise ValueError("CTM release changed. Review the new archive before updating the pin.")
        archive.write_bytes(data)
    if sha256(archive.read_bytes()).hexdigest() != CTM_SHA:
        raise ValueError("Unexpected CTM archive")
    with ZipFile(archive) as bundle:
        bundle.extractall(PROJECT)
    for name in ("index.qmd", "_quarto.yml", "classroom.css", "boot.js"):
        shutil.copyfile(SOURCE / name, PROJECT / name)
    quarto = shutil.which("quarto")
    if not quarto:
        raise RuntimeError("Install Quarto first")
    subprocess.run([quarto, "render"], cwd=PROJECT, check=True)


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
        output.writestr("ev3_dc/NOTICE", "ev3_dc 0.9.10.2, Christoph Gaukel. GPL-3.0-or-later.\n"
                        "Brick Studio uses a reduced __init__.py and omits USB loading in ev3.py.\n")


def web_editor():
    editor = SITE / "editor"
    shutil.copytree(ROOT / "studio/dist/editor", editor, dirs_exist_ok=True)
    for name in ("worker.js", "serial.js", "browser.js"):
        shutil.copyfile(SOURCE / name, editor / name)
    path = editor / "index.html"
    body = path.read_text(encoding="utf-8")
    body = body.replace('id="download" hidden', 'id="download"').replace(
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
    # Mirror the dependencies used by this particular page. No dynamic package installs.
    page = SITE / "index.html"
    html = page.read_text(encoding="utf8")
    for package, parts in {
        "monaco-editor": ["min/vs/loader.js", "min/vs/editor", "min/vs/base",
                          "min/vs/basic-languages/python"],
        "@fortawesome/fontawesome-free": ["js/all.min.js"],
        "mathjax": ["es5/tex-chtml-full.js", "es5/output/chtml/fonts/woff-v2"],
    }.items():
        src = modules / package
        version = json.loads((src / "package.json").read_text(encoding="utf8"))["version"]
        url = f"https://cdn.jsdelivr.net/npm/{package}@{version}/"
        if url not in html:
            raise ValueError(f"Review CTM dependency {package}")
        base = "vendor/" + package + "/"
        html = html.replace(url, "./" + base)
        for part in parts:
            dest = SITE / base / part
            dest.parent.mkdir(exist_ok=True, parents=True)
            if (src / part).is_dir():
                shutil.copytree(src / part, dest, dirs_exist_ok=True)
            else:
                shutil.copyfile(src / part, dest)
        for licence in src.glob("LICENSE*"):
            shutil.copyfile(licence, SITE / base / licence.name)
    html = html.replace("https://cdn.jsdelivr.net/pyodide/v0.28.3/full/", "./runtime/full/")
    html = html.replace('"indexURL": "./runtime/full/"', '"indexURL": new URL("./runtime/full/",document.baseURI).href')
    page.write_text(html, encoding="utf8")
    shutil.copyfile(PROJECT / "LICENSE", SITE / "ctm-LICENSE.txt")
    shutil.copyfile(PROJECT / "resolved-repos.json", SITE / "ctm-sources.json")


def offline():
    # CTM registers one same-origin worker for isolation. Keep its page bootstrap
    # and serve that same scope from one versioned, completely installed cache.
    target = SITE / "coi-serviceworker.js"
    sw = target.read_text(encoding="utf8")
    marker = 'if (typeof window === "undefined") {'
    if sw.count(marker) != 1 or sw.count("fetch(request).then(resp =>") != 1:
        raise ValueError("Check the CTM worker before changing the offline build")
    assets = sorted(f for f in SITE.rglob("*") if f.is_file() and f != target)
    version = sha256(sw.encode())
    for asset in assets:
        version.update(asset.relative_to(SITE).as_posix().encode())
        version.update(asset.read_bytes())
    worker = (SOURCE / "offline.js").read_text(encoding="utf8")
    version.update(worker.encode())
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
    offline()
