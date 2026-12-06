#!/usr/bin/env python3
"""news-image-20261207 route A - broadsheet classic, reworked.

Renders one 1024x1024 broadsheet page from stories.py:
masthead, navy hero (with Bitcoin price chart), 4x3 grid of large
cards EACH WITH A DRAWN ILLUSTRATION, a THE DAY IN NUMBERS strip,
a one-liner strip, UTC timeline, schematic world map,
DATE CHECK, footer.

FIT gate: every text element is measured before it is drawn.
Any overflow is a build failure: the violation is printed and
the process exits 1. Nothing is silently truncated.
Deterministic: same stories.py in, same bytes out.
"""
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from stories import (  # noqa: E402
    STORIES, MAP_BLOCKS, TIMELINE, DATE_CHECK, FOOTER,
    NUMBERS, BTC_CLOSES, BTC_LOW,
)

W = H = 1024
MARGIN = 16
CONTENT_W = W - 2 * MARGIN  # 992

PAPER = (248, 244, 236)
INK = (25, 25, 25)
MUTED = (90, 86, 76)
RULE = (25, 25, 25)
CARD_LINE = (201, 194, 178)
NAVY = (22, 35, 61)
NAVY_SOFT = (58, 74, 110)
GOLD = (212, 175, 105)
RED = (166, 30, 30)
TEAL = (14, 107, 107)
NAVY_CHIP = (31, 58, 95)
PIC_BG = (240, 236, 224)
GREEN = (27, 120, 60)
ORANGE = (204, 102, 0)

FONT_DIR = Path("/usr/share/fonts/truetype")
SERIF_B = str(FONT_DIR / "liberation" / "LiberationSerif-Bold.ttf")
SERIF = str(FONT_DIR / "liberation" / "LiberationSerif-Regular.ttf")
SERIF_I = str(FONT_DIR / "liberation" / "LiberationSerif-Italic.ttf")
SANS = str(FONT_DIR / "dejavu" / "DejaVuSans.ttf")
SANS_B = str(FONT_DIR / "dejavu" / "DejaVuSans-Bold.ttf")
SANS_I = str(FONT_DIR / "liberation" / "LiberationSans-Italic.ttf")

VIOLATIONS = []


def font(path, size):
    return ImageFont.truetype(path, size)


def measure(text, path, size):
    f = font(path, size)
    return f.getlength(text)


def wrap(text, path, size, max_w):
    """Greedy word wrap; returns list of lines that each fit max_w."""
    f = font(path, size)
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = f"{cur} {word}".strip()
        if f.getlength(trial) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def require(name, text, path, size, max_w, max_lines=1):
    """FIT gate: text must fit max_w (and max_lines after wrapping)."""
    lines = wrap(text, path, size, max_w)
    f = font(path, size)
    for ln in lines:
        if f.getlength(ln) > max_w:
            VIOLATIONS.append(
                f"{name}: line too wide ({ln[:60]!r} at {size}px in {max_w}px)"
            )
    if len(lines) > max_lines:
        VIOLATIONS.append(
            f"{name}: {len(lines)} lines > {max_lines} "
            f"({text[:60]!r} at {size}px in {max_w}px)"
        )
    return lines


def draw_wrapped(draw, lines, x, y, path, size, fill, leading):
    f = font(path, size)
    for i, line in enumerate(lines):
        draw.text((x, y + i * leading), line, font=f, fill=fill)
    return y + len(lines) * leading


def chip(draw, x, y, label, bg, fg=(255, 255, 255), size=10, pad_x=6, pad_y=3):
    """Right-aligned label chip; returns left edge."""
    f = font(SANS_B, size)
    w = int(f.getlength(label)) + 2 * pad_x
    h = size + 2 * pad_y
    draw.rounded_rectangle([x - w, y, x, y + h], radius=2, fill=bg)
    draw.text((x - w + pad_x, y + pad_y - 1), label, font=f, fill=fg)
    return x - w


LABEL_BG = {"OFFICIAL": NAVY_CHIP, "REPORTED": TEAL, "CLAIM": RED}


def draw_pin(draw, cx, cy, num, r=11, fill=RED, fg=(255, 255, 255)):
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=fill)
    f = font(SANS_B, 13)
    t = str(num)
    tw = f.getlength(t)
    draw.text((cx - tw / 2, cy - 8), t, font=f, fill=fg)


# ----------------------------------------------------------------------
# Pictograms: small drawn scenes for every big card, inside a panel.
# Each draws inside the box (bx0, by0, bx1, by1); cx/cy = box centre.
# ----------------------------------------------------------------------
def draw_pic(draw, kind, bx0, by0, bx1, by1):
    draw.rectangle([bx0, by0, bx1, by1], fill=PIC_BG, outline=CARD_LINE, width=1)
    cx = (bx0 + bx1) // 2
    cy = (by0 + by1) // 2
    pad = 6
    x0, y0, x1, y1 = bx0 + pad, by0 + pad, bx1 - pad, by1 - pad
    if kind == "btc":
        # Gold coin with B + rising line.
        draw.ellipse([cx - 20, cy - 20, cx + 20, cy + 20], fill=GOLD,
                     outline=(150, 115, 40), width=2)
        f = font(SERIF_B, 26)
        t = "B"
        draw.text((cx - f.getlength(t) / 2, cy - 16), t, font=f, fill=NAVY)
        draw.line([(x0, y1 - 4), (x0 + 14, y1 - 16), (x0 + 26, y1 - 10),
                   (x1, y0 + 2)], fill=GREEN, width=3)
        draw.polygon([(x1 - 6, y0 + 2), (x1, y0 + 2), (x1, y0 + 8)], fill=GREEN)
    elif kind == "burst":
        # Explosion starburst.
        pts = []
        import math
        for i in range(16):
            ang = i * math.pi / 8
            r = 24 if i % 2 == 0 else 10
            pts.append((cx + r * math.cos(ang), cy + r * math.sin(ang)))
        draw.polygon(pts, fill=ORANGE, outline=RED)
        draw.ellipse([cx - 8, cy - 8, cx + 8, cy + 8], fill=RED)
    elif kind == "strikes":
        # Three incoming streaks + burst.
        for dx in (-18, 0, 18):
            draw.line([(cx + dx, y0), (cx + dx - 6, cy - 2)], fill=RED, width=3)
        draw.ellipse([cx - 12, cy - 4, cx + 12, cy + 16], fill=ORANGE,
                     outline=RED)
        draw.ellipse([cx - 5, cy + 2, cx + 5, cy + 10], fill=RED)
    elif kind == "rocket":
        # Missile arc + flame.
        draw.polygon([(cx - 6, y0 + 18), (cx, y0), (cx + 6, y0 + 18)],
                     fill=NAVY)
        draw.rectangle([cx - 6, y0 + 18, cx + 6, y0 + 34], fill=NAVY)
        draw.polygon([(cx - 4, y0 + 34), (cx, y0 + 46), (cx + 4, y0 + 34)],
                     fill=ORANGE)
        draw.arc([x0, y1 - 18, x1, y1 + 6], 0, 180, fill=TEAL, width=2)
    elif kind == "crosshair":
        draw.ellipse([cx - 20, cy - 20, cx + 20, cy + 20], outline=RED, width=3)
        draw.line([(cx, y0), (cx, cy - 12)], fill=RED, width=2)
        draw.line([(cx, cy + 12), (cx, y1)], fill=RED, width=2)
        draw.line([(x0, cy), (cx - 12, cy)], fill=RED, width=2)
        draw.line([(cx + 12, cy), (x1, cy)], fill=RED, width=2)
        draw.ellipse([cx - 4, cy - 4, cx + 4, cy + 4], fill=RED)
    elif kind == "placard":
        draw.rectangle([x0 + 4, y0 + 6, x1 - 4, y0 + 30], fill=(255, 255, 255),
                       outline=INK, width=2)
        draw.line([(cx, y0 + 30), (cx, y1)], fill=INK, width=3)
        draw.line([(x0 + 10, y0 + 14), (x1 - 10, y0 + 14)], fill=RED, width=3)
        draw.line([(x0 + 10, y0 + 22), (x1 - 14, y0 + 22)], fill=INK, width=2)
        for dx in (-16, 0, 16):
            draw.ellipse([cx + dx - 3, y1 - 8, cx + dx + 3, y1 - 2], fill=MUTED)
    elif kind == "tanker":
        # Hull + stack + flame.
        draw.polygon([(x0, y0 + 34), (x1, y0 + 34), (x1 - 6, y1 - 10),
                      (x0 + 6, y1 - 10)], fill=NAVY)
        draw.rectangle([cx - 12, y0 + 16, cx - 2, y0 + 34], fill=RED)
        draw.rectangle([cx + 4, y0 + 22, cx + 12, y0 + 34], fill=TEAL)
        draw.polygon([(cx + 14, y0 + 12), (cx + 19, y0 + 2), (cx + 24, y0 + 12)],
                     fill=ORANGE)
        draw.line([(x0, y1 - 4), (x1, y1 - 4)], fill=TEAL, width=2)
    elif kind == "chip":
        draw.rectangle([cx - 16, cy - 16, cx + 16, cy + 16], fill=NAVY,
                       outline=GOLD, width=2)
        draw.rectangle([cx - 7, cy - 7, cx + 7, cy + 7], fill=GOLD)
        for dx in (-16, -5, 5, 16):
            draw.line([(cx + dx, cy - 16), (cx + dx, cy - 24)], fill=INK, width=2)
            draw.line([(cx + dx, cy + 16), (cx + dx, cy + 24)], fill=INK, width=2)
    elif kind == "capitol":
        draw.pieslice([cx - 16, y0 + 4, cx + 16, y0 + 28], 180, 360, fill=NAVY)
        draw.rectangle([x0 + 4, y0 + 26, x1 - 4, y1 - 6], fill=(255, 255, 255),
                       outline=NAVY, width=2)
        for dx in (-12, 0, 12):
            draw.line([(cx + dx, y0 + 30), (cx + dx, y1 - 10)], fill=NAVY,
                      width=2)
        draw.line([(x0 + 4, y1 - 6), (x1 - 4, y1 - 6)], fill=NAVY, width=3)
    elif kind == "chart":
        # Rising bars.
        heights = [12, 20, 16, 28, 36]
        bw = 8
        for i, hh in enumerate(heights):
            bx = x0 + 2 + i * (bw + 2)
            draw.rectangle([bx, y1 - hh, bx + bw, y1], fill=TEAL)
        draw.line([(x0, y1 - 40), (x1, y0 + 6)], fill=GREEN, width=2)
    elif kind == "globe":
        draw.ellipse([cx - 20, cy - 20, cx + 20, cy + 20], outline=TEAL, width=3)
        draw.ellipse([cx - 8, cy - 20, cx + 8, cy + 20], outline=TEAL, width=2)
        draw.line([(x0, cy), (x1, cy)], fill=TEAL, width=2)
        draw.arc([x0, cy - 12, x1, cy + 12], 0, 360, fill=TEAL, width=1)
    elif kind == "ball":
        draw.ellipse([cx - 20, cy - 20, cx + 20, cy + 20], fill=(255, 255, 255),
                     outline=INK, width=2)
        draw.polygon([(cx, cy - 9), (cx + 9, cy - 3), (cx + 6, cy + 8),
                      (cx - 6, cy + 8), (cx - 9, cy - 3)], fill=INK)
        for (sx, sy) in [(0, -20), (19, -6), (12, 16), (-12, 16), (-19, -6)]:
            draw.line([(cx, cy), (cx + sx, cy + sy)], fill=INK, width=1)
    elif kind == "scales":
        draw.line([(cx, y0 + 6), (cx, y1 - 8)], fill=INK, width=3)
        draw.line([(x0 + 6, y0 + 12), (x1 - 6, y0 + 12)], fill=INK, width=3)
        for sx in (x0 + 8, x1 - 8):
            draw.line([(sx, y0 + 12), (sx, y0 + 26)], fill=INK, width=2)
            draw.polygon([(sx - 9, y0 + 26), (sx + 9, y0 + 26), (sx, y0 + 36)],
                         outline=INK, width=2)
        draw.line([(x0 + 6, y1 - 8), (x1 - 6, y1 - 8)], fill=INK, width=3)
    else:
        draw.ellipse([cx - 14, cy - 14, cx + 14, cy + 14], outline=RED, width=3)
        draw.text((cx - 5, cy - 9), "?", font=font(SANS_B, 18), fill=RED)


def draw_masthead(draw):
    title = "THE WORLD IN ONE PAGE"
    lines = require("masthead title", title, SERIF_B, 38, 620)
    draw_wrapped(draw, lines, MARGIN, 10, SERIF_B, 38, INK, 44)
    date = "MONDAY 7 DECEMBER 2026"
    dw = measure(date, SERIF_B, 20)
    draw.text((W - MARGIN - dw, 16), date, font=font(SERIF_B, 20), fill=INK)
    sub = "THE DAY'S NEWS, IN ONE IMAGE"
    require("masthead sub", sub, SANS_B, 11, 400)
    draw.text((MARGIN, 54), sub, font=font(SANS_B, 11), fill=MUTED)
    meta = "30 STORIES  ·  10 REGIONS  ·  4 CLAIMS FLAGGED"
    mw = measure(meta, SANS_B, 11)
    draw.text((W - MARGIN - mw, 54), meta, font=font(SANS_B, 11), fill=MUTED)
    draw.line([(MARGIN, 72), (W - MARGIN, 72)], fill=RULE, width=2)
    draw.line([(MARGIN, 75), (W - MARGIN, 75)], fill=RULE, width=1)


def draw_hero(draw, story):
    x0, y0, x1, y1 = MARGIN, 78, W - MARGIN, 192
    draw.rectangle([x0, y0, x1, y1], fill=NAVY)
    draw_pin(draw, x0 + 22, y0 + 24, story["id"], r=13, fill=GOLD, fg=NAVY)
    head = story["headline"]
    lines = require("hero headline", head, SERIF_B, 31, 640, max_lines=1)
    draw_wrapped(draw, lines, x0 + 44, y0 + 8, SERIF_B, 31, (255, 255, 255), 36)
    body_w = 640
    blines = require("hero body", story["body"], SANS, 14, body_w, max_lines=2)
    y = draw_wrapped(draw, blines, x0 + 44, y0 + 44, SANS, 14,
                     (232, 232, 232), 16)
    why = "WHY IT MATTERS: " + story["why"]
    wlines = require("hero why", why, SANS_I, 13, body_w, max_lines=1)
    y = draw_wrapped(draw, wlines, x0 + 44, y + 1, SANS_I, 13, GOLD, 16)
    src = story["source"] + "  ·  " + story["label"]
    require("hero source", src, SANS, 10, body_w, max_lines=1)
    if y + 4 + 12 > y1 - 4:
        VIOLATIONS.append(f"hero source bottom {y + 16} > panel bottom {y1}")
    draw.text((x0 + 44, y + 4), src, font=font(SANS, 10), fill=(180, 190, 210))
    # Right fact box: the price, plus a 4-day closes chart.
    bx0, bx1 = 728, x1 - 14
    draw.line([(bx0 - 12, y0 + 12), (bx0 - 12, y1 - 12)], fill=NAVY_SOFT, width=1)
    big = "$46,478"
    bw = measure(big, SERIF_B, 30)
    draw.text((bx0 + (bx1 - bx0 - bw) / 2, y0 + 8), big,
              font=font(SERIF_B, 30), fill=(255, 255, 255))
    sub1 = "AT 18:01 UTC - FINNHUB"
    sw = measure(sub1, SANS_B, 10)
    draw.text((bx0 + (bx1 - bx0 - sw) / 2, y0 + 44), sub1,
              font=font(SANS_B, 10), fill=GOLD)
    # Chart: closes Dec 3-6, low marker.
    ch_x0, ch_x1 = bx0 + 4, bx1 - 4
    ch_y0, ch_y1 = y0 + 62, y1 - 16
    vals = [v for _, v in BTC_CLOSES]
    lo, hi = min(vals + [BTC_LOW]), max(vals)
    def cy_of(v):
        return ch_y1 - (v - lo) / (hi - lo) * (ch_y1 - ch_y0)
    pts = []
    for i, (_, v) in enumerate(BTC_CLOSES):
        px = ch_x0 + (ch_x1 - ch_x0) * i / (len(BTC_CLOSES) - 1)
        pts.append((px, cy_of(v)))
    draw.line([pts[0], pts[1], pts[2], pts[3]], fill=GOLD, width=2)
    for (px, py) in pts:
        draw.ellipse([px - 3, py - 3, px + 3, py + 3], fill=(255, 255, 255))
    # Low marker.
    lx = ch_x0 + (ch_x1 - ch_x0) * 2 / 3
    ly = cy_of(BTC_LOW)
    draw.line([(lx, ly), (lx, ly)], fill=RED, width=1)
    draw.ellipse([lx - 3, ly - 3, lx + 3, ly + 3], outline=RED, width=2)
    lab = "DEC 3 - DEC 6  -  LOW $40,782 SAT"
    lw = measure(lab, SANS_B, 9)
    draw.text((bx0 + (bx1 - bx0 - lw) / 2, y1 - 13), lab,
              font=font(SANS_B, 9), fill=(232, 232, 232))


def draw_big_card(draw, story, x0, y0, w, h):
    draw.rectangle([x0, y0, x0 + w, y0 + h], fill=(255, 255, 255),
                   outline=CARD_LINE, width=1)
    draw.rectangle([x0, y0, x0 + w, y0 + 4], fill=RED)
    inner = 12
    tx = x0 + inner
    top_y = y0 + 10
    draw_pin(draw, tx + 9, top_y + 8, story["id"], r=10)
    region = story["region"].upper()
    require(f"card {story['id']} region", region, SANS_B, 10, 130)
    draw.text((tx + 24, top_y + 3), region, font=font(SANS_B, 10), fill=MUTED)
    chip(draw, x0 + w - inner, top_y, story["label"], LABEL_BG[story["label"]])
    # Illustration panel, right column.
    pic_x0 = x0 + w - inner - 56
    pic_y0 = y0 + 28
    pic_y1 = y0 + h - 10
    draw_pic(draw, story.get("pic", "?"), pic_x0, pic_y0, x0 + w - inner, pic_y1)
    text_w = pic_x0 - tx - 8
    hlines = require(f"card {story['id']} headline", story["headline"],
                     SERIF_B, 14, text_w, max_lines=2)
    y = draw_wrapped(draw, hlines, tx, y0 + 28, SERIF_B, 14, INK, 16)
    blines = require(f"card {story['id']} body", story["body"],
                     SANS, 10, text_w, max_lines=2)
    y = draw_wrapped(draw, blines, tx, y + 3, SANS, 10, (51, 51, 51), 12)
    why = "WHY: " + story["why"]
    require(f"card {story['id']} why", why, SANS_I, 10, text_w, max_lines=1)
    why_y = y + 3
    draw.text((tx, why_y), why, font=font(SANS_I, 10), fill=(90, 30, 30))
    src = story["source"]
    require(f"card {story['id']} source", src, SANS, 8, text_w, max_lines=1)
    src_y = why_y + 12
    if src_y + 10 > y0 + h - 4:
        VIOLATIONS.append(
            f"card {story['id']} source bottom {src_y + 10} > card bottom {y0 + h}"
        )
    draw.text((tx, src_y), src, font=font(SANS, 8), fill=MUTED)


def draw_grid(draw):
    bigs = [s for s in STORIES if s["kind"] == "big" and s["id"] != 1]
    assert len(bigs) == 12, f"expected 12 grid cards, got {len(bigs)}"
    cw, ch = 322, 114
    gap_x, gap_y = 13, 7
    y_start = 194
    for i, story in enumerate(bigs):
        row, col = divmod(i, 3)
        x0 = MARGIN + col * (cw + gap_x)
        y0 = y_start + row * (ch + gap_y)
        draw_big_card(draw, story, x0, y0, cw, ch)


def draw_numbers(draw):
    y0 = 674
    heading = "THE DAY IN NUMBERS"
    require("numbers heading", heading, SANS_B, 12, 220)
    draw.text((MARGIN, y0), heading, font=font(SANS_B, 12), fill=INK)
    x = MARGIN + 190
    parts = []
    for label, value in NUMBERS:
        parts.append((label, value))
    # Draw as: VALUE label  -  VALUE label ... in one line.
    segs = []
    for label, value in parts:
        segs.append((value, SANS_B, 13, INK))
        segs.append((" " + label, SANS, 11, MUTED))
        segs.append(("    ", SANS, 11, MUTED))
    total = sum(measure(t, p, s) for (t, p, s, _) in segs)
    if total > CONTENT_W - 190:
        VIOLATIONS.append(f"numbers strip {total:.0f}px > {CONTENT_W - 190}px")
    cx = x
    for (t, p, s, fill) in segs:
        draw.text((cx, y0 + 1), t, font=font(p, s), fill=fill)
        cx += measure(t, p, s)
    draw.line([(MARGIN, y0 + 20), (W - MARGIN, y0 + 20)], fill=CARD_LINE, width=1)


def draw_one_liners(draw):
    y0 = 700
    heading = "ALSO TODAY"
    require("strip heading", heading, SANS_B, 13, 200)
    draw.text((MARGIN, y0), heading, font=font(SANS_B, 13), fill=INK)
    draw.line([(MARGIN + 110, y0 + 8), (W - MARGIN, y0 + 8)],
              fill=CARD_LINE, width=1)
    ones = [s for s in STORIES if s["kind"] == "one-liner"]
    assert len(ones) == 17, f"expected 17 one-liners, got {len(ones)}"
    col_w = 488
    row_h = 13
    for i, s in enumerate(ones):
        col, row = divmod(i, 9)
        x = MARGIN + col * (col_w + 16)
        y = y0 + 18 + row * row_h
        lead = f"{s['headline']} - "
        rest = f"{s['body']} - {s['source']} - {s['label']}"
        total = measure(lead, SANS_B, 11) + measure(rest, SANS, 11)
        if total > col_w:
            VIOLATIONS.append(
                f"one-liner {s['id']}: {total:.0f}px > {col_w}px "
                f"({lead + rest[:40]!r})"
            )
        draw.text((x, y), lead, font=font(SANS_B, 11), fill=INK)
        lx = x + measure(lead, SANS_B, 11)
        draw.text((lx, y), rest, font=font(SANS, 11), fill=(51, 51, 51))


def draw_timeline(draw):
    y0 = 839
    heading = "THE OVERNIGHT CYCLE - DEC 7 IN ASIA (TIMES UTC)"
    require("timeline heading", heading, SANS_B, 12, 600)
    draw.text((MARGIN, y0), heading, font=font(SANS_B, 12), fill=INK)
    line_y = y0 + 26
    x_start, x_end = MARGIN + 10, W - MARGIN - 10
    draw.line([(x_start, line_y), (x_end, line_y)], fill=RULE, width=1)
    n = len(TIMELINE)
    for i, (when, what) in enumerate(TIMELINE):
        cx = x_start + (x_end - x_start) * i / (n - 1)
        draw.ellipse([cx - 4, line_y - 4, cx + 4, line_y + 4], fill=RED)
        tw = measure(when, SANS_B, 9)
        tx = min(max(cx - tw / 2, MARGIN), W - MARGIN - tw)
        draw.text((tx, y0 + 12), when, font=font(SANS_B, 9), fill=INK)
        wlines = require(f"timeline {i}", what, SANS, 9, 140, max_lines=1)
        ty = line_y + 8
        for j, ln in enumerate(wlines):
            lw = measure(ln, SANS, 9)
            lx = min(max(cx - lw / 2, MARGIN), W - MARGIN - lw)
            draw.text((lx, ty + j * 11), ln, font=font(SANS, 9),
                      fill=MUTED)


def draw_map(draw):
    y0 = 884
    heading = "WHERE IT HAPPENED - SCHEMATIC, NOT TO SCALE"
    require("map heading", heading, SANS_B, 12, 600)
    draw.text((MARGIN, y0), heading, font=font(SANS_B, 12), fill=INK)
    blocks = MAP_BLOCKS
    widths = [200, 280, 170, 130, 160]
    assert sum(widths) + 4 * 13 == CONTENT_W, "map widths must fill content"
    x = MARGIN
    by = y0 + 20
    bh = 36
    for block, bw in zip(blocks, widths):
        draw.rectangle([x, by, x + bw, by + bh], fill=(255, 255, 255),
                       outline=CARD_LINE, width=1)
        require(f"map {block['region']}", block["region"], SANS_B, 10, bw - 10)
        draw.text((x + 8, by + 3), block["region"], font=font(SANS_B, 10),
                  fill=MUTED)
        px = x + 8
        for num in block["numbers"]:
            draw_pin(draw, px + 9, by + bh - 12, num, r=10)
            px += 26
        x += bw + 13


def draw_date_check(draw):
    y0 = 944
    heading = "DATE CHECK - DELIBERATELY LEFT OUT"
    require("datecheck heading", heading, SANS_B, 11, 500)
    draw.text((MARGIN, y0), heading, font=font(SANS_B, 11), fill=RED)
    y = y0 + 15
    for i, line in enumerate(DATE_CHECK):
        require(f"datecheck {i}", line, SANS, 10, CONTENT_W, max_lines=1)
        draw.text((MARGIN, y + i * 12), line, font=font(SANS, 10), fill=MUTED)


def draw_footer(draw):
    y0 = 980
    draw.line([(MARGIN, y0), (W - MARGIN, y0)], fill=RULE, width=1)
    y = y0 + 6
    for i, line in enumerate(FOOTER):
        require(f"footer {i}", line, SANS, 9, CONTENT_W, max_lines=1)
        draw.text((MARGIN, y + i * 11), line, font=font(SANS, 9), fill=MUTED)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    draw = ImageDraw.Draw(img)
    hero = next(s for s in STORIES if s["id"] == 1)
    draw_masthead(draw)
    draw_hero(draw, hero)
    draw_grid(draw)
    draw_numbers(draw)
    draw_one_liners(draw)
    draw_timeline(draw)
    draw_map(draw)
    draw_date_check(draw)
    draw_footer(draw)
    if VIOLATIONS:
        print("FIT GATE FAILED - %d violation(s):" % len(VIOLATIONS))
        for v in VIOLATIONS:
            print("  " + v)
        sys.exit(1)
    out = HERE / "entry.png"
    img.save(out, "PNG")
    print(f"FIT OK - wrote {out} ({out.stat().st_size} bytes, {W}x{H})")


if __name__ == "__main__":
    main()
