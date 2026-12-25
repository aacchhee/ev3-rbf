"""One pinned Quarto toolchain for the native reader and Pages site."""

from pathlib import Path
import shutil
import subprocess

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "classroom"
BUILD = ROOT / "build"


def render(project, source, files):
    project.mkdir(exist_ok=True, parents=True)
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
