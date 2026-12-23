# /// script
# requires-python = ">=3.12"
# dependencies = ["pymupdf==2.3"]
# ///
"""Render a PDF deck to images and crop figures out of it.

    uv run slides.py render deck.pdf out/
    uv run slides.py crop deck.pdf out/early-stopping.png --slide 3 --box 0.45 0.15 0.95 0.85

`render` writes one PNG per slide and lists the regions that look like figures. `crop` cuts a region
from the page itself rather than extracting the embedded image, so axis labels, arrows and other
text drawn on top of an image are kept.
"""

import argparse
import logging
import sys
from pathlib import Path

import pymupdf

log = logging.getLogger(__name__)

RENDER_DPI = 110
CROP_DPI = 220
MIN_AREA = 0.04  # share of the slide; smaller regions are logos, bullets and icons
MAX_AREA = 0.90  # larger regions are backgrounds


def _figure_regions(page: pymupdf.Page) -> list[pymupdf.Rect]:
    """Return the regions covered by images or clustered vector drawings."""
    slide_area = page.rect.get_area()
    # a full-slide background would merge every drawing on the slide into one cluster
    drawings = [d for d in page.get_drawings() if d["rect"].get_area() < MAX_AREA * slide_area]
    images = [pymupdf.Rect(info["bbox"]) for info in page.get_image_info()]
    candidates = [*images, *page.cluster_drawings(drawings=drawings)]
    regions: list[pymupdf.Rect] = []
    for rect in sorted(candidates, key=lambda r: r.get_area(), reverse=True):
        visible = rect & page.rect
        if not MIN_AREA <= visible.get_area() / slide_area <= MAX_AREA:
            continue
        if any(region.contains(visible) for region in regions):
            continue
        regions.append(visible)
    return regions


def _as_fractions(rect: pymupdf.Rect, page: pymupdf.Page) -> str:
    width, height = page.rect.width, page.rect.height
    box = (rect.x0 / width, rect.y0 / height, rect.x1 / width, rect.y1 / height)
    return " ".join(f"{value:.2f}" for value in box)


def render(deck: Path, out_dir: Path) -> None:
    """Write every slide as a PNG and log the regions that look like figures."""
    out_dir.mkdir(parents=True, exist_ok=True)
    with pymupdf.open(deck) as pages:
        for number in range(1, len(pages) + 1):
            page = pages[number - 1]
            page.get_pixmap(dpi=RENDER_DPI).save(out_dir / f"slide-{number:03d}.png")
            regions = [_as_fractions(rect, page) for rect in _figure_regions(page)]
            log.info("slide %d: %s", number, "; ".join(regions) or "no region detected")


def crop(deck: Path, out_file: Path, slide: int, box: tuple[float, float, float, float]) -> None:
    """Write one region of a slide as a PNG. `box` is x0 y0 x1 y1 as fractions of the slide."""
    x0, y0, x1, y1 = box
    if not (0 <= x0 < x1 <= 1 and 0 <= y0 < y1 <= 1):
        sys.exit(f"Invalid box {box}: give x0 y0 x1 y1 between 0 and 1, from the top left corner")
    with pymupdf.open(deck) as pages:
        if not 1 <= slide <= len(pages):
            sys.exit(f"Slide {slide} doesn't exist: the deck has slides 1 to {len(pages)}")
        page = pages[slide - 1]
        width, height = page.rect.width, page.rect.height
        clip = pymupdf.Rect(x0 * width, y0 * height, x1 * width, y1 * height)
        out_file.parent.mkdir(parents=True, exist_ok=True)
        page.get_pixmap(dpi=CROP_DPI, clip=clip).save(out_file)
    log.info("wrote %s", out_file)


def main() -> None:
    """Parse the command line and run the chosen command."""
    logging.basicConfig(level=logging.INFO, format="%(message)s", stream=sys.stdout)
    parser = argparse.ArgumentParser(description="Render a PDF deck and crop figures out of it.")
    commands = parser.add_subparsers(dest="command", required=True)

    render_args = commands.add_parser("render", help="write every slide as a PNG")
    render_args.add_argument("deck", type=Path)
    render_args.add_argument("out_dir", type=Path)

    crop_args = commands.add_parser("crop", help="write one region of a slide as a PNG")
    crop_args.add_argument("deck", type=Path)
    crop_args.add_argument("out_file", type=Path)
    crop_args.add_argument("--slide", type=int, required=True, help="slide number, from 1")
    crop_args.add_argument(
        "--box",
        type=float,
        nargs=4,
        required=True,
        metavar=("X0", "Y0", "X1", "Y1"),
        help="fractions of the slide, from the top left corner",
    )

    args = parser.parse_args()
    if args.command == "render":
        render(args.deck, args.out_dir)
        return
    crop(args.deck, args.out_file, args.slide, tuple(args.box))


if __name__ == "__main__":
    main()
