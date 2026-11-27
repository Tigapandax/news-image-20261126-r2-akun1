"""Ship the painted news poster as this entry's output file.

``draw.py`` (Pillow, build time only) paints ``entry.png`` once.
This module is the whole entrypoint: it checks the PNG header,
then copies the file into the harness output directory. It uses
only the Python standard library and touches no network.
"""

from __future__ import annotations

import os
import shutil
from pathlib import Path

PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
POSTER = "entry.png"


def _output_root() -> Path:
    override = os.environ.get("MAKEFUN_OUTPUT_DIR")
    return Path(override) if override else Path("/output")


def _confirm_png(path: Path) -> None:
    with path.open("rb") as handle:
        head = handle.read(len(PNG_MAGIC))
    if head != PNG_MAGIC:
        raise SystemExit(f"not a PNG poster: {path}")


def main() -> None:
    poster = Path(__file__).resolve().parent / POSTER
    if not poster.is_file():
        raise SystemExit(f"poster missing next to entrypoint: {poster}")
    _confirm_png(poster)
    out_dir = _output_root()
    out_dir.mkdir(parents=True, exist_ok=True)
    placed = out_dir / POSTER
    shutil.copyfile(poster, placed)
    print(f"entry ready: {placed} ({placed.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
