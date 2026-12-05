#!/usr/bin/env python3
"""Draw the front page of THE WORLD TODAY for Saturday 5 December 2026.

Deterministic: fixed layout, fixed fonts, no clock, no network.
Output: entry.png, 1024x1024, <= 1 MiB.
"""
import textwrap
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
MARGIN = 44
INK = (18, 18, 18)
RED = (178, 34, 34)
GREY = (96, 96, 96)
LIGHT = (232, 232, 232)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, width):
    """Greedy word wrap to a pixel width."""
    lines = []
    for para in text.split("\n"):
        words, cur = para.split(), ""
        for w in words:
            trial = (cur + " " + w).strip()
            if draw.textlength(trial, font=fnt) <= width:
                cur = trial
            else:
                if cur:
                    lines.append(cur)
                cur = w
        if cur:
            lines.append(cur)
    return lines


def draw_block(draw, x, y, width, kicker, headline, body, hf, bf, kf):
    """One story: red kicker, bold headline, small body. Returns bottom y."""
    draw.text((x, y), kicker.upper(), font=kf, fill=RED)
    y += 22
    for ln in wrap(draw, headline, hf, width):
        draw.text((x, y), ln, font=hf, fill=INK)
        y += hf.size + 4
    y += 2
    for ln in wrap(draw, body, bf, width):
        draw.text((x, y), ln, font=bf, fill=INK)
        y += bf.size + 5
    return y


def main():
    img = Image.new("RGB", (W, H), "white")
    d = ImageDraw.Draw(img)

    mast = font(SERIF_B, 74)
    date_f = font(SANS_B, 20)
    lead_h = font(SERIF_B, 40)
    head_f = font(SERIF_B, 25)
    body_f = font(SANS, 17)
    kick_f = font(SANS_B, 15)
    foot_f = font(SANS_B, 16)

    # --- masthead ---
    title = "THE WORLD TODAY"
    tw = d.textlength(title, font=mast)
    d.text(((W - tw) / 2, 14), title, font=mast, fill=INK)
    d.line([(MARGIN, 104), (W - MARGIN, 104)], fill=INK, width=3)
    d.line([(MARGIN, 110), (W - MARGIN, 110)], fill=INK, width=1)
    dateline = "SATURDAY 5 DECEMBER 2026  |  ONE IMAGE, THE WHOLE WORLD"
    dw = d.textlength(dateline, font=date_f)
    d.text(((W - dw) / 2, 120), dateline, font=date_f, fill=RED)

    # --- lead story ---
    y = 152
    d.text((MARGIN, y), "LEAD STORY", font=kick_f, fill=RED)
    y += 24
    lead = "Kim Jong Un concludes first state\nvisit to China, meets Xi Jinping"
    for ln in lead.split("\n"):
        d.text((MARGIN, y), ln, font=lead_h, fill=INK)
        y += 48
    y += 4
    lead_body = ("North Korea's leader wraps up his first state visit to Beijing, "
                 "holding talks with President Xi Jinping as the two neighbours "
                 "signal closer ties.")
    for ln in wrap(d, lead_body, body_f, W - 2 * MARGIN):
        d.text((MARGIN, y), ln, font=body_f, fill=INK)
        y += 23
    y += 14
    d.line([(MARGIN, y), (W - MARGIN, y)], fill=INK, width=2)
    y += 16

    # --- two columns of stories ---
    col_w = (W - 2 * MARGIN - 28) // 2
    left_x, right_x = MARGIN, MARGIN + col_w + 28
    ly = draw_block(d, left_x, y, col_w, "Russia",
                    "Fire at Sarov nuclear research centre kills five",
                    "Blaze at the closed nuclear city leaves five dead; "
                    "officials say there is no radiation risk.",
                    head_f, body_f, kick_f)
    ly += 18
    ly = draw_block(d, left_x, ly, col_w, "Ukraine",
                    "Russian strikes kill 25 in Kyiv, damage German embassy",
                    "Germany summons the Russian ambassador after its "
                    "embassy is hit in the overnight bombardment.",
                    head_f, body_f, kick_f)
    ly += 18
    ly = draw_block(d, left_x, ly, col_w, "Gaza",
                    "Winter rains flood Gaza displacement camps",
                    "Families shelter in tents as storms swamp the camps; "
                    "Israel approves a pilot deployment of foreign peacekeepers.",
                    head_f, body_f, kick_f)

    ry = draw_block(d, right_x, y, col_w, "Africa",
                    "UN appeals for $2.8bn to fight famine in Horn of Africa",
                    "Millions face acute hunger as drought and conflict "
                    "deepen the crisis across the region.",
                    head_f, body_f, kick_f)
    ry += 18
    ry = draw_block(d, right_x, ry, col_w, "Climate",
                    "WMO: supersized El Niño to persist into 2027",
                    "The powerful El Niño event will keep driving extreme "
                    "weather well into next year, forecasters warn.",
                    head_f, body_f, kick_f)
    ry += 18
    ry = draw_block(d, right_x, ry, col_w, "Chess",
                    "Gukesh draws Game 7 vs Sindarov in World Championship",
                    "The title match stays level after a hard-fought "
                    "seventh game.",
                    head_f, body_f, kick_f)
    ry += 18
    ry = draw_block(d, right_x, ry, col_w, "India",
                    "RBI hikes repo rate 50bps to 6%",
                    "India's central bank tightens policy to anchor "
                    "inflation.",
                    head_f, body_f, kick_f)

    y = max(ly, ry) + 10
    d.line([(MARGIN, y), (W - MARGIN, y)], fill=INK, width=2)
    y += 12
    foot = ("ALSO TODAY:  World Soil Day  •  Spain's right wins election  •  "
            "Norway ousts Nobel Peace Committee head")
    for ln in wrap(d, foot, foot_f, W - 2 * MARGIN):
        d.text((MARGIN, y), ln, font=foot_f, fill=GREY)
        y += 22
    y += 8
    d.line([(MARGIN, y), (W - MARGIN, y)], fill=LIGHT, width=1)
    y += 10
    credit = "Compiled from wire reports  •  All stories dated 5 December 2026"
    d.text((MARGIN, y), credit, font=font(SANS, 14), fill=GREY)

    out = Path(__file__).with_name("entry.png")
    img.save(out, "PNG", optimize=True)
    size = out.stat().st_size
    assert img.size == (1024, 1024), f"bad size {img.size}"
    assert size <= 1_048_576, f"entry.png too big: {size} bytes"
    print(f"wrote {out} {img.size} {size} bytes")


if __name__ == "__main__":
    main()
