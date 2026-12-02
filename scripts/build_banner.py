#!/usr/bin/env python3
"""Refresh the legacy PNG banner from the checked-in OBSCVЯA artwork, never from a remote avatar."""
from pathlib import Path
from PIL import Image

ASSETS = Path(__file__).resolve().parents[1] / "assets"
SOURCE = ASSETS / "images" / "brand" / "banner.jpg"
OUT = ASSETS / "hero.png"


def main():
    with Image.open(SOURCE) as image:
        image.convert("RGB").save(OUT, "PNG", optimize=True)
    print(f"Updated {OUT.name}: {OUT.stat().st_size} bytes")


if __name__ == "__main__":
    main()
