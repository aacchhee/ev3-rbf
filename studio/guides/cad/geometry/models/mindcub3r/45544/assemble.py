"""Generate the Education pose using the shared fixtures and caption data."""
from pathlib import Path
import runpy

if __name__ == "__main__":
    runpy.run_path(str(Path(__file__).resolve().parents[1] / "assemble.py"))["make"](True)
