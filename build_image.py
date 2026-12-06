#!/usr/bin/env python3
"""Draw the 6 December 2026 world-news image (1024x1024 PNG).

Deterministic: fixed text, fixed fonts, no clock, no network, no random.
Run: python3 build_image.py  ->  writes entry.png next to this file.
"""
import math
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).parent
W, H = 1024, 1024

PAPER = (246, 241, 229)
NAVY = (16, 35, 63)
GOLD = (201, 162, 39)
INK = (24, 24, 24)
MUTED = (74, 74, 74)
RULE = (196, 186, 166)
WHITE = (255, 255, 255)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

# (tag, accent colour, headline, summary)
STORIES = [
    (
        "UNITED STATES",
        (31, 78, 121),
        "Fort Hood gunman executed by firing squad",
        "Nidal Hasan, who killed 13 people in 2009, is put to death "
        "at Fort Hood, Texas.",
    ),
    (
        "CHINA",
        (176, 58, 46),
        "Tunnel fire kills 26 in China",
        "A truck catches fire in a Fujian expressway tunnel; "
        "26 people die.",
    ),
    (
        "PAKISTAN",
        (30, 132, 73),
        "Eight hostages killed in Pakistan mine attack",
        "Gunmen storm the Reko Diq copper mine; Australians and a "
        "South African are among the dead.",
    ),
    (
        "MIDDLE EAST",
        (125, 60, 152),
        "Saudi coalition strikes Houthis after Riyadh threat",
        "Strikes answer Houthi threats on Riyadh as US-Iran tensions "
        "rise over the Gulf.",
    ),
    (
        "UKRAINE",
        (46, 134, 193),
        "MI6: 600,000 Russian troops killed in Ukraine",
        "Britain's spy chief puts Russia's dead past 600,000 as the "
        "war nears its fifth year.",
    ),
]


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def centred(draw, y, text, fnt, fill, cx=W // 2):
    draw.text((cx, y), text, font=fnt, fill=fill, anchor="ma")


def star_points(cx, cy, r_out, r_in):
    pts = []
    for i in range(10):
        r = r_out if i % 2 == 0 else r_in
        a = -math.pi / 2 + i * math.pi / 5
        pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    return pts


def draw_icon(draw, kind, box, colour):
    """White pictogram inside the coloured square `box` (x, y, size)."""
    x, y, s = box
    cx, cy = x + s // 2, y + s // 2
    if kind == 0:  # star (USA)
        draw.polygon(star_points(cx, cy, 36, 15), fill=WHITE)
    elif kind == 1:  # flame (China tunnel fire)
        draw.polygon(
            [
                (cx, cy - 38),
                (cx + 26, cy + 2),
                (cx + 16, cy + 30),
                (cx - 16, cy + 30),
                (cx - 26, cy + 2),
            ],
            fill=WHITE,
        )
        draw.polygon(
            [
                (cx, cy - 8),
                (cx + 12, cy + 14),
                (cx + 7, cy + 28),
                (cx - 7, cy + 28),
                (cx - 12, cy + 14),
            ],
            fill=GOLD,
        )
    elif kind == 2:  # mountains (Pakistan mine)
        draw.polygon(
            [(cx - 40, cy + 28), (cx - 10, cy - 28), (cx + 14, cy + 28)],
            fill=WHITE,
        )
        draw.polygon(
            [(cx - 6, cy + 28), (cx + 18, cy - 12), (cx + 40, cy + 28)],
            fill=WHITE,
        )
    elif kind == 3:  # crescent moon and star (Middle East)
        draw.ellipse([cx - 30, cy - 32, cx + 30, cy + 32], fill=WHITE)
        draw.ellipse([cx - 14, cy - 32, cx + 46, cy + 32], fill=colour)
        draw.polygon(star_points(cx + 18, cy - 16, 10, 4), fill=WHITE)
    else:  # shield (Ukraine): white border, accent centre, white star
        draw.polygon(
            [
                (cx - 30, cy - 30),
                (cx + 30, cy - 30),
                (cx + 30, cy + 2),
                (cx, cy + 34),
                (cx - 30, cy + 2),
            ],
            fill=WHITE,
        )
        draw.polygon(
            [
                (cx - 19, cy - 19),
                (cx + 19, cy - 19),
                (cx + 19, cy + 0),
                (cx, cy + 22),
                (cx - 19, cy + 0),
            ],
            fill=colour,
        )
        draw.polygon(star_points(cx, cy - 2, 9, 4), fill=WHITE)


def build():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # Masthead.
    d.rectangle([0, 0, W, 164], fill=NAVY)
    centred(d, 22, "THE WORLD IN ONE PICTURE", font(SERIF_B, 52), WHITE)
    centred(d, 104, "SUNDAY  6  DECEMBER  2026", font(SANS_B, 28), GOLD)

    # Gold strip.
    d.rectangle([0, 164, W, 204], fill=GOLD)
    centred(
        d, 172, "FIVE STORIES THAT DEFINED THE DAY",
        font(SANS_B, 24), NAVY,
    )

    # Story rows.
    text_x = 150
    text_w = W - text_x - 28
    tag_f = font(SANS_B, 18)
    head_f = font(SANS_B, 29)
    sum_f = font(SANS, 20)
    for i, (tag, colour, headline, summary) in enumerate(STORIES):
        y0 = 204 + i * 148
        if i:
            d.line([0, y0, W, y0], fill=RULE, width=2)
        # Icon square.
        d.rectangle([26, y0 + 24, 126, y0 + 124], fill=colour)
        draw_icon(d, i, (26, y0 + 24, 100), colour)
        # Tag.
        d.text((text_x, y0 + 12), tag, font=tag_f, fill=colour)
        # Headline (up to 2 lines).
        head_lines = wrap(d, headline, head_f, text_w)[:2]
        hy = y0 + 38
        for line in head_lines:
            d.text((text_x, hy), line, font=head_f, fill=INK)
            hy += 34
        # Summary (2 lines if the headline took 1, else 1).
        max_sum = 2 if len(head_lines) == 1 else 1
        sum_lines = wrap(d, summary, sum_f, text_w)[:max_sum]
        sy = hy + 4
        for line in sum_lines:
            d.text((text_x, sy), line, font=sum_f, fill=MUTED)
            sy += 25

    # Footer.
    d.rectangle([0, 944, W, H], fill=NAVY)
    d.line([0, 944, W, 944], fill=GOLD, width=3)
    centred(
        d, 962,
        "Sources: Reuters, AP, BBC, Al Jazeera and state media",
        font(SANS, 18), WHITE,
    )
    centred(
        d, 990,
        "All five stories reported on 6 December 2026",
        font(SANS, 17), GOLD,
    )

    out = HERE / "entry.png"
    img.save(out, format="PNG")
    print(f"wrote {out} ({out.stat().st_size} bytes)")


if __name__ == "__main__":
    build()
