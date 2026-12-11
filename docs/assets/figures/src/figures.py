#!/usr/bin/env python3
"""Figures for the README. Run: python3 figures.py  (writes next to this folder)."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from figkit import Fig  # noqa: E402

OUT = Path(__file__).resolve().parent.parent


def pipeline() -> Fig:
    """One mockup image through the five stages to a single index.html."""
    f = Fig(
        800, 452,
        "One 800 by 600 mockup with a navy header, a dark sidebar, a light content area and a "
        "grey footer goes through five stages: load the image, find the header, sidebar and "
        "footer bands by brightness, pick a dominant colour per region, and write one "
        "index.html whose CSS gives the header and footer 15 percent of the height, the "
        "sidebar 25 percent of the width, and each region its colour.",
    )
    f.tag(20, 22, "One mockup, end to end")
    w, gap, x0, y, h = 140, 15, 20, 36, 56
    cols = [
        ("Mockup", "mockup.png", "plain"),
        ("Load", "image_loader.py", "plain"),
        ("Find regions", "layout_detector.py", "accent"),
        ("Pick colours", "color_extractor.py", "plain"),
        ("Write page", "html_generator.py", "plain"),
    ]
    notes = [
        "800 x 600 px.\nNavy header, dark sidebar, light content, grey footer.",
        "load_image\nRGB array of shape 600 x 800 x 3.",
        "detect_layout_regions\nChecks three fixed bands: top 15%, left 25%, bottom 15%. A band is kept when its brightness differs from the image mean by more than 15% of the mean.",
        "extract_colors\nK-means picks 3 colours per region; the first one is used.",
        "generate_css, write_output\nSizes become vh and vw units; colours become CSS.",
    ]
    for i, (t, s, k) in enumerate(cols):
        x = x0 + i * (w + gap)
        f.box(x, y, w, h, t, s, kind=k, id=f"c{i}")
        f.text(x + 2, y + h + 22, notes[i], "note", width=(w - 30) if i == 4 else (w - 4))
    for i in range(4):
        f.link(f"c{i}", f"c{i + 1}")
    f.group(20, 270, 760, 142, "output/index.html", id="out")
    ax = x0 + 4 * (w + gap) + w - 12
    f.arrow((ax, y + h), (ax, 270), _ends=("c4", "out"))
    # wireframe of the page
    wx, wy = 36, 298
    f.box(wx, wy, 250, 26, ".header", kind="surface", id="wh")
    f.box(wx, wy + 30, 78, 40, ".sidebar", kind="surface", id="ws")
    f.box(wx + 82, wy + 30, 168, 40, ".content", kind="surface", id="wc")
    f.box(wx, wy + 74, 250, 26, ".footer", kind="surface", id="wf")
    cx = 330
    rows = [
        (".header", "height 15vh", "rgb(30, 40, 90)"),
        (".sidebar", "width 25vw", "rgb(20, 30, 60)"),
        (".content", "fills the rest", "rgb(235, 235, 235)"),
        (".footer", "height 15vh", "rgb(60, 60, 60)"),
    ]
    for i, (a, b, c) in enumerate(rows):
        yy = 322 + i * 24
        f.text(cx, yy, a, "code")
        f.text(cx + 80, yy, b, "code")
        f.text(cx + 230, yy, c, "code")
    f.text(20, 436, "Only the colours are read from the image; the band sizes are fixed. The divs are empty: no text, images or script.", "say")
    return f


if __name__ == "__main__":
    print(pipeline().save(OUT / "pipeline"))
