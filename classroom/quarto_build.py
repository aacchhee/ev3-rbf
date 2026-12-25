"""One pinned Quarto toolchain for the native reader and Pages site."""

from hashlib import sha256
from pathlib import Path
import shutil
import subprocess
from urllib.request import urlopen
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "classroom"
BUILD = ROOT / "build"
CTM = "https://erasmus-ctm.github.io/ctm-assessment/ctm-assessment.zip"
CTM_SHA = "47c37300ea7021cc17c7f79947eb13501f02e4b184ffd407a4528c33096edfed"


def install_ctm(project):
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
        bundle.extractall(project)


def render(project, source, files):
    project.mkdir(exist_ok=True, parents=True)
    if source == SOURCE:
        install_ctm(project)
    for name in files:
        dest = project / name
        dest.parent.mkdir(exist_ok=True, parents=True)
        shutil.copyfile(source / name, dest)
    quarto = shutil.which("quarto")
    if not quarto:
        raise RuntimeError("Install Quarto first")
    subprocess.run([quarto, "render"], cwd=project, check=True)


if __name__ == "__main__":
    lessons = ROOT / "studio/guides/lessons"
    files = [p.relative_to(lessons) for p in lessons.rglob("*")
             if p.suffix == ".qmd" or p.name == "_quarto.yml" or
             (p.parent.name in {"enterprise", "discovery"} and p.name.startswith("page-"))]
    render(BUILD / "quarto-guides", lessons, files)
