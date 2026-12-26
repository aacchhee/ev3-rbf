"""Entry point used by the combined LEGO model checker."""
from pathlib import Path
from subprocess import run
import sys

ROOT = Path(__file__).resolve().parent


def verify(path):
    from plates import prepare

    if Path(path).resolve() != ROOT/'model.ldr':
        raise ValueError(f'Unexpected EV3RSTORM model path {path}')
    run([sys.executable, '-B', str(ROOT/'check_fit.py'), '--library',
         str(prepare.BUILD/'ldraw-library.zip')], check=True)
