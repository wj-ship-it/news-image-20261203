#!/usr/bin/env python3
"""Render a newspaper front page summarising 3 December 2026 world news.

Outputs news-frontpage.png (1024x1024 RGB) next to this script.
Only depends on Pillow and the system DejaVu fonts.
"""
import textwrap
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (248, 244, 236)
INK = (17, 17, 17)
RED = (139, 26, 26)
GREY = (90, 86, 78)

FONT_DIR = Path("/usr/share/fonts/truetype/dejavu")
SERIF_BOLD = str(FONT_DIR / "DejaVuSerif-Bold.ttf")
SANS = str(FONT_DIR / "DejaVuSans.ttf")
SANS_BOLD = str(FONT_DIR / "DejaVuSans-Bold.ttf")

STORIES = [
    (
        "HUANG GRILLED ON CHINA TIES",
        "Nvidia chief Jensen Huang is pressed for hours by the Senate "
        "Banking Committee over China links and chip smuggling.",
    ),
    (
        "KYIV MALL HIT, 4 DEAD",
        "A Russian strike hits a Kyiv shopping centre, killing at least "
        "four; Berlin summons the envoy as its embassy is hit.",
    ),
    (
        "TANKER BLAZE IN HORMUZ",
        "An oil tanker explodes and burns after striking a sea mine while "
        "leaving the Strait of Hormuz, Iran's navy says.",
    ),
    (
        "WORLD PASSES 2\u00b0C IN NOVEMBER",
        "Global temperatures top pre-industrial levels by over 2\u00b0C in a "
        "month for the first time on record, Copernicus says.",
    ),
    (
        "NEPAL DECLARES 3,915 DEAD",
        "Nepal declares nearly 4,000 missing since the August floods "
        "legally dead, clearing the way for death certificates.",
    ),
    (
        "EISENKOT NEARS GOVERNMENT",
        "Israel's prime minister-elect Gadi Eisenkot nears a coalition "
        "deal as allies break ranks to back an Arab-backed pact.",
    ),
]


def wrap(draw, text, font, width):
    """Greedy word wrap returning lines that fit `width` pixels."""
    lines = []
    for para in text.split("\n"):
        words = para.split()
        cur = ""
        for word in words:
            trial = f"{cur} {word}".strip()
            if draw.textlength(trial, font=font) <= width:
                cur = trial
            else:
                if cur:
                    lines.append(cur)
                cur = word
        if cur:
            lines.append(cur)
    return lines


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # --- masthead ------------------------------------------------------
    d.line([(48, 28), (976, 28)], fill=INK, width=2)
    d.line([(48, 34), (976, 34)], fill=INK, width=1)
    masthead = ImageFont.truetype(SERIF_BOLD, 56)
    title = "THE WORLD FRONT PAGE"
    d.text(((W - d.textlength(title, font=masthead)) / 2, 52),
           title, font=masthead, fill=INK)
    date_font = ImageFont.truetype(SANS_BOLD, 24)
    date = "3  D E C E M B E R  2 0 2 6"
    d.text(((W - d.textlength(date, font=date_font)) / 2, 128),
           date, font=date_font, fill=RED)
    d.line([(48, 168), (976, 168)], fill=INK, width=3)
    d.line([(48, 174), (976, 174)], fill=INK, width=1)

    # --- story grid: two columns x three rows -------------------------
    head_font = ImageFont.truetype(SANS_BOLD, 30)
    body_font = ImageFont.truetype(SANS, 19)
    col_x = [48, 528]
    col_w = 448
    row_y = [196, 436, 676]
    block_h = 224

    for i, (headline, summary) in enumerate(STORIES):
        x = col_x[i % 2]
        y = row_y[i // 2]

        # red index square
        d.rectangle([x, y + 4, x + 26, y + 30], fill=RED)
        num_font = ImageFont.truetype(SANS_BOLD, 18)
        num = str(i + 1)
        d.text((x + (26 - d.textlength(num, font=num_font)) / 2, y + 5),
               num, font=num_font, fill=PAPER)

        tx = x + 38
        tw = col_w - 38
        head_lines = wrap(d, headline, head_font, tw)
        assert len(head_lines) <= 2, f"headline too long: {headline}"
        hy = y
        for line in head_lines:
            d.text((tx, hy), line, font=head_font, fill=INK)
            hy += 38

        body_lines = wrap(d, summary, body_font, tw)
        assert len(body_lines) <= 3, f"summary too long: {summary}"
        by = hy + 10
        for line in body_lines:
            d.text((tx, by), line, font=body_font, fill=INK)
            by += 28

        # separator under each block except the last row
        if i // 2 < 2:
            d.line([(x, y + block_h - 6), (x + col_w, y + block_h - 6)],
                   fill=(200, 192, 178), width=1)

    # --- footer --------------------------------------------------------
    d.line([(48, 920), (976, 920)], fill=INK, width=3)
    foot_font = ImageFont.truetype(SANS, 19)
    foot = "Six stories that shaped the day  \u00b7  THE WORLD FRONT PAGE  \u00b7  3 December 2026"
    d.text(((W - d.textlength(foot, font=foot_font)) / 2, 938),
           foot, font=foot_font, fill=GREY)

    out = Path(__file__).resolve().parent / "news-frontpage.png"
    img.save(out, "PNG")
    print(f"wrote {out} ({out.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
