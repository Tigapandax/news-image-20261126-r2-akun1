"""Deliver the finished news poster as this entry's output.

Only the standard library is used here. The poster is painted ahead
of time by ``draw.py`` (Pillow, build time); this module just moves
the finished PNG into the directory the harness hands it.

Check the flow locally with::

    MAKEFUN_OUTPUT_DIR=/tmp/out26r2 python3 main.py
"""

from __future__ import annotations

import os
import shutil
from pathlib import Path

ENTRY = "entry.png"


def _poster_path() -> Path:
    """The finished poster, sitting beside this module."""
    return Path(__file__).resolve().parent / ENTRY


def _target_dir() -> Path:
    """The harness output directory, or /output when it is unset."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def _ship() -> Path:
    """Place the poster in the output directory; return where it landed."""
    source = _poster_path()
    if not source.is_file():
        raise SystemExit(f"poster not found beside this module: {source}")
    target = _target_dir()
    target.mkdir(parents=True, exist_ok=True)
    dest = target / ENTRY
    shutil.copyfile(source, dest)
    return dest


def run() -> None:
    placed = _ship()
    print(f"entry ready: {placed} ({placed.stat().st_size} bytes)")


if __name__ == "__main__":
    run()
