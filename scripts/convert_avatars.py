"""Copies avatar pictures into content/avatars as 600 px WebP (light for git, sharp on screen).

Usage:  python scripts/convert_avatars.py <folder or files…>
The originals are not touched. Then add the new avatar to content/avatars/colors.yaml and
names.yaml (keys are the .webp names) and run content/avatars/avatares.py.
Needs Pillow (requirements-dev.txt).
"""

import sys
from pathlib import Path

from PIL import Image

SIZE = 600  # the biggest avatar on screen is 12rem (the winner): enough even at 3x
QUALITY = 90
IMAGES = {".png", ".jpg", ".jpeg", ".webp", ".gif"}
TARGET = Path(__file__).resolve().parent.parent / "content" / "avatars"


def convert(source: Path) -> Path:
    target = TARGET / f"{source.stem}.webp"
    with Image.open(source) as image:
        image = image.convert("RGBA")
        image.thumbnail((SIZE, SIZE), Image.LANCZOS)
        image.save(target, "WEBP", quality=QUALITY, method=6)
    return target


def main(paths: list[str]) -> None:
    TARGET.mkdir(parents=True, exist_ok=True)
    sources = []
    for name in paths:
        path = Path(name)
        sources += sorted(p for p in path.iterdir() if p.suffix.lower() in IMAGES) if path.is_dir() else [path]
    for source in sources:
        target = convert(source)
        print(f"{source.name} ({source.stat().st_size // 1024} KB) -> {target.name} ({target.stat().st_size // 1024} KB)")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    main(sys.argv[1:])
