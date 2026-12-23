#!/usr/bin/env python3
"""Export logo sizes from the supplied PNG masters. Requires Pillow only here."""

from hashlib import sha256
import json
from pathlib import Path

from PIL import Image


ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "assets" / "brand"
SIZES = {
    "textured": (64, 128, 180, 192, 256, 400, 512, 1024),
    "simplified": (16, 32, 48, 64, 128, 180, 192, 256, 400, 512, 1024),
}


def square_export(master, size, background=None, padding=None):
    """Keep the complete source canvas; add space without cropping the strand."""
    # The supplied masters already contain space. An additional 5% per side
    # gives >=25% of the ball diameter beyond the visible mark, including tail.
    inner = size - 2 * padding if padding is not None else round(size * 0.9)
    resized = master.resize((inner, inner), Image.Resampling.LANCZOS)
    canvas = Image.new("RGBA", (size, size), background or (0, 0, 0, 0))
    offset = (size - inner) // 2
    canvas.alpha_composite(resized, (offset, offset))
    return canvas


def main():
    inventory = []

    def record(path, variant, usage, image):
        inventory.append({
            "path": path.relative_to(ROOT).as_posix(),
            "variant": variant,
            "width": image.width,
            "height": image.height,
            "usage": usage,
            "sha256": sha256(path.read_bytes()).hexdigest(),
        })

    def save(image, relative, variant, usage):
        path = ASSETS / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        image.save(path)
        record(path, variant, usage, image)

    for variant, sizes in SIZES.items():
        source = ASSETS / "masters" / f"knitagents-logo-{variant}.png"
        with Image.open(source) as original:
            master = original.convert("RGBA")
        if master.size != (1024, 1024):
            raise ValueError(f"Expected a 1024 x 1024 master: {source}")
        record(source, variant, "Unmodified supplied master", master)
        for size in sizes:
            save(square_export(master, size), f"png/knitagents-logo-{variant}-{size}.png",
                 variant, "Transparent square logo")

        if variant == "textured":
            for theme, color in (("light", "#FFFFFF"), ("dark", "#0F172A")):
                save(square_export(master, 180, color, padding=20),
                     f"icons/apple-touch-icon-{theme}-180.png", variant,
                     "Opaque touch icon; 20px source-canvas inset")
            # Logo-only canvases, ready for a future social card composition.
            # The 256px logo tile sits centrally; these contain no wordmark/copy.
            for theme, color in (("light", "#FFFFFF"), ("dark", "#0F172A")):
                card = Image.new("RGBA", (1280, 640), color)
                card.alpha_composite(square_export(master, 256), (512, 192))
                save(card, f"social/knitagents-logo-canvas-{theme}-1280x640.png",
                     variant, "Logo-only social canvas; 256px tile, no text")

    favicon_path = ASSETS / "icons" / "favicon.ico"
    favicon_path.parent.mkdir(parents=True, exist_ok=True)
    # Supply each frame directly so all favicon sizes use the same PNG exports.
    frames = []
    for size in (16, 32, 48):
        with Image.open(ASSETS / "png" / f"knitagents-logo-simplified-{size}.png") as frame:
            frames.append(frame.copy())
    frames[-1].save(favicon_path, format="ICO", sizes=[(s, s) for s in (16, 32, 48)],
                    append_images=frames[:-1])
    record(favicon_path, "simplified", "ICO with 16, 32 and 48px frames", frames[-1])
    inventory[-1]["frames"] = [16, 32, 48]
    (ASSETS / "manifest.json").write_text(
        json.dumps({"assets": inventory}, indent=2) + "\n", encoding="utf-8")
    print(f"Recorded {len(inventory)} assets in assets/brand/manifest.json")


if __name__ == "__main__":
    main()
