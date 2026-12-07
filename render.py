#!/usr/bin/env python3
"""Deterministic 1024x1024 world-news page for Sunday 6 December 2026.

Entry 3: 36 date-checked stories, 13 original flat illustrations drawn with
Pillow primitives, a pin map, a big-number strip, region chips and a UTC
timeline. Sunday-night results replace the stale "still counting / still
scheduled" cards from Entry 2. All strings pass through T(), which records
their ink box so that check.py/analyze300.py can verify overflow, collisions
and 300px legibility.
"""
import json
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
W = H = 1024
M = 20

BG = (247, 243, 234)
INK = (15, 16, 19)
RED = (158, 26, 22)
BLUE = (20, 52, 88)
MUT = (40, 42, 48)
LINE = (190, 181, 164)
PALE = (238, 231, 216)
CARD = (255, 253, 248)
GREEN = (36, 92, 62)
GOLD = (166, 112, 24)

FD = "/usr/share/fonts/truetype/noto/"
F_DATE = FD + "NotoSansDisplay-CondensedBlack.ttf"
F_BLACK = FD + "NotoSansDisplay-Black.ttf"
F_CB = FD + "NotoSansDisplay-CondensedBlack.ttf"
F_BOLD = FD + "NotoSansDisplay-Bold.ttf"
F_SEMI = FD + "NotoSansDisplay-SemiBold.ttf"
F_MED = FD + "NotoSansDisplay-Medium.ttf"
F_REG = FD + "NotoSansDisplay-Regular.ttf"
F_COND = FD + "NotoSansDisplay-CondensedSemiBold.ttf"

_fonts = {}
records = []
warnings = []
cards = []


def font(path, size):
    key = (path, size)
    if key not in _fonts:
        _fonts[key] = ImageFont.truetype(path, size)
    return _fonts[key]


def tw(s, f):
    return f.getlength(s)


def wrap(s, f, maxw):
    out, cur = [], ""
    for word in s.split():
        t = (cur + " " + word).strip()
        if tw(t, f) <= maxw or not cur:
            cur = t
        else:
            out.append(cur)
            cur = word
    if cur:
        out.append(cur)
    return out


def fit(s, path, hi, lo, maxw, maxlines):
    if "\n" in s:
        parts = s.split("\n")
        for size in range(hi, lo - 1, -1):
            f = font(path, size)
            if all(tw(part, f) <= maxw for part in parts):
                return f, parts
        f = font(path, lo)
        lines = []
        for part in parts:
            lines.extend(wrap(part, f, maxw) or [part])
        if len(lines) > maxlines:
            warnings.append(f"FIT {s!r}: {len(lines)} lines at {lo}px")
        return f, lines
    for size in range(hi, lo - 1, -1):
        f = font(path, size)
        lines = wrap(s, f, maxw)
        if len(lines) <= maxlines:
            return f, lines
    f = font(path, lo)
    lines = wrap(s, f, maxw)
    if len(lines) > maxlines:
        warnings.append(f"FIT {s!r}: {len(lines)} lines at {lo}px")
    return f, lines


def T(d, x, y, s, f, fill, tag, anchor="lt", floor=8):
    d.text((x, y), s, font=f, fill=fill, anchor=anchor)
    x0, y0, x1, y1 = d.textbbox((x, y), s, font=f, anchor=anchor)
    records.append({"tag": tag, "text": s, "size": f.size, "x": x0, "y": y0,
                    "x1": x1, "y1": y1, "floor": floor})
    return y1


def TL(d, x, y, lines, f, fill, tag, lh, floor=8):
    for i, ln in enumerate(lines):
        T(d, x, y + i * lh, ln, f, fill, f"{tag}-{i}", floor=floor)


def chip(d, x, y, s, fill, fg, tag, pad=3, floor=6):
    f = font(F_BOLD, 7)
    w = tw(s, f) + pad * 2
    h = 11
    d.rounded_rectangle([x, y, x + w, y + h], radius=2, fill=fill)
    T(d, x + pad, y + 1, s, f, fg, tag, floor=floor)
    return w


# ---------------------------------------------------------------- illustrations
def scene(d, key, x0, y0, x1, y1):
    """Original flat-vector-style illustration, drawn only with primitives."""
    w, h = x1 - x0, y1 - y0
    d.rectangle([x0, y0, x1, y1], fill=(218, 226, 230))
    if key == "hormuz":
        d.rectangle([x0, y0, x1, y1], fill=(34, 42, 55))
        d.rectangle([x0, y0 + h * .55, x1, y1], fill=(18, 62, 92))
        for i in range(6):
            yy = y0 + h * .63 + i * h * .055
            d.line([x0, yy, x1, yy], fill=(70, 126, 154), width=1)
        d.polygon([(x0 + w * .12, y0 + h * .55), (x0 + w * .78, y0 + h * .55),
                   (x0 + w * .70, y0 + h * .78), (x0 + w * .18, y0 + h * .78)], fill=(204, 92, 40))
        d.rectangle([x0 + w * .28, y0 + h * .33, x0 + w * .48, y0 + h * .53], fill=(235, 231, 219))
        d.rectangle([x0 + w * .50, y0 + h * .39, x0 + w * .68, y0 + h * .53], fill=(210, 160, 56))
        d.polygon([(x0 + w * .42, y0 + h * .33), (x0 + w * .47, y0 + h * .17),
                   (x0 + w * .52, y0 + h * .33)], fill=(219, 74, 38))
        d.polygon([(x0 + w * .55, y0 + h * .39), (x0 + w * .59, y0 + h * .20),
                   (x0 + w * .64, y0 + h * .39)], fill=(230, 116, 42))
        for i in range(4):
            d.ellipse([x0 + w * (.48 + i * .07), y0 + h * (.10 - i * .015),
                       x0 + w * (.58 + i * .07), y0 + h * (.22 - i * .015)], fill=(70, 68, 66))
    elif key == "gaza":
        d.rectangle([x0, y0, x1, y1], fill=(26, 34, 52))
        for i in range(8):
            xx = x0 + w * ((i * .41) % 1)
            yy = y0 + h * ((i * .27) % .45)
            d.ellipse([xx, yy, xx + 1.4, yy + 1.4], fill=(210, 210, 196))
        for i, hh in enumerate([.30, .46, .26, .52, .36]):
            xx = x0 + w * (.04 + i * .20)
            d.rectangle([xx, y0 + h * (.92 - hh), xx + w * .15, y0 + h * .92], fill=(42, 46, 58))
            d.rectangle([xx + w * .03, y0 + h * (.92 - hh + .05), xx + w * .06, y0 + h * .92], fill=(226, 196, 92))
        d.polygon([(x0 + w * .30, y0 + h * .30), (x0 + w * .58, y0 + h * .18),
                   (x0 + w * .54, y0 + h * .24), (x0 + w * .30, y0 + h * .34)], fill=(160, 168, 178))
        d.polygon([(x0 + w * .52, y0 + h * .58), (x0 + w * .86, y0 + h * .30),
                   (x0 + w * .62, y0 + h * .70)], fill=(230, 132, 38))
        d.polygon([(x0 + w * .58, y0 + h * .60), (x0 + w * .78, y0 + h * .40),
                   (x0 + w * .66, y0 + h * .72)], fill=(250, 210, 90))
        d.ellipse([x0 + w * .50, y0 + h * .60, x0 + w * .62, y0 + h * .72], fill=(250, 240, 200))
        d.ellipse([x0 + w * .52, y0 + h * .62, x0 + w * .60, y0 + h * .70], fill=(220, 70, 38))
    elif key == "tornado":
        d.rectangle([x0, y0, x1, y1], fill=(88, 98, 96))
        d.rectangle([x0, y0 + h * .62, x1, y1], fill=(104, 108, 86))
        d.polygon([(x0 + w * .34, y0 + h * .06), (x0 + w * .60, y0 + h * .06),
                   (x0 + w * .52, y0 + h * .30), (x0 + w * .58, y0 + h * .52),
                   (x0 + w * .44, y0 + h * .76), (x0 + w * .48, y0 + h * .52),
                   (x0 + w * .40, y0 + h * .28)], fill=(48, 52, 54))
        for i in range(3):
            d.ellipse([x0 + w * (.34 + i * .02), y0 + h * (.10 + i * .10),
                       x0 + w * (.60 - i * .02), y0 + h * (.20 + i * .10)], fill=(62, 66, 68))
        d.rectangle([x0 + w * .08, y0 + h * .48, x0 + w * .28, y0 + h * .66], fill=(226, 218, 196))
        d.polygon([(x0 + w * .04, y0 + h * .48), (x0 + w * .18, y0 + h * .34),
                   (x0 + w * .32, y0 + h * .48)], fill=(120, 56, 44))
        d.rectangle([x0 + w * .70, y0 + h * .52, x0 + w * .92, y0 + h * .68], fill=(214, 206, 184))
        d.polygon([(x0 + w * .66, y0 + h * .52), (x0 + w * .81, y0 + h * .38),
                   (x0 + w * .96, y0 + h * .52)], fill=(110, 52, 42))
        for i, (xx, yy) in enumerate([(.12, .74), (.30, .82), (.62, .76), (.86, .80)]):
            d.line([x0 + w * xx, y0 + h * yy, x0 + w * (xx + .06), y0 + h * (yy - .06)],
                   fill=(210, 200, 176), width=2)
    elif key == "israel":
        d.rectangle([x0, y0, x1, y1], fill=(226, 217, 200))
        d.rectangle([x0 + w * .08, y0 + h * .34, x0 + w * .74, y0 + h * .76], fill=(236, 231, 219))
        for i in range(4):
            xx = x0 + w * (.13 + i * .15)
            d.rectangle([xx, y0 + h * .40, xx + w * .06, y0 + h * .74], fill=(190, 181, 164))
        d.polygon([(x0 + w * .06, y0 + h * .34), (x0 + w * .41, y0 + h * .15),
                   (x0 + w * .76, y0 + h * .34)], fill=(42, 55, 76))
        d.ellipse([x0 + w * .78, y0 + h * .06, x0 + w * .96, y0 + h * .26], fill=(255, 253, 248))
        d.ellipse([x0 + w * .81, y0 + h * .09, x0 + w * .93, y0 + h * .23], fill=(158, 26, 22))
        d.line([x0 + w * .87, y0 + h * .16, x0 + w * .87, y0 + h * .11], fill=(255, 253, 248), width=2)
        d.line([x0 + w * .87, y0 + h * .16, x0 + w * .91, y0 + h * .16], fill=(255, 253, 248), width=2)
        # 47-seat change bloc, ten dots per row
        for i in range(47):
            xx = x0 + w * (.10 + (i % 10) * .078)
            yy = y0 + h * (.80 + (i // 10) * .042)
            d.ellipse([xx, yy, xx + w * .030, yy + h * .030], fill=(20, 52, 88))
    elif key == "gambia":
        d.rectangle([x0, y0, x1, y1], fill=(228, 190, 90))
        d.rectangle([x0, y0 + h * .62, x1, y1], fill=(170, 112, 48))
        d.rectangle([x0 + w * .10, y0 + h * .38, x0 + w * .40, y0 + h * .78], fill=(122, 128, 134))
        d.ellipse([x0 + w * .10, y0 + h * .32, x0 + w * .40, y0 + h * .46], fill=(178, 182, 186))
        d.ellipse([x0 + w * .10, y0 + h * .72, x0 + w * .40, y0 + h * .84], fill=(86, 92, 98))
        cols = [(188, 54, 44), (34, 92, 140), (232, 198, 62), (54, 128, 74)]
        for i, c in enumerate(cols):
            xx = x0 + w * (.52 + (i % 2) * .10)
            yy = y0 + h * (.30 + (i // 2) * .14)
            d.ellipse([xx, yy, xx + w * .07, yy + h * .10], fill=c)
            d.ellipse([xx + w * .015, yy + h * .02, xx + w * .030, yy + h * .045], fill=(255, 255, 255))
        # result bars: Barrow 39.25% then Darboe 34.50%
        for i, (bx, bh, c) in enumerate([(.58, .48, (188, 54, 44)), (.74, .42, (34, 92, 140))]):
            d.rectangle([x0 + w * bx, y0 + h * (.80 - bh), x0 + w * (bx + .10), y0 + h * .80], fill=c)
        d.line([x0 + w * .56, y0 + h * .80, x0 + w * .86, y0 + h * .80], fill=(62, 40, 28), width=2)
        d.line([x0 + w * .62, y0 + h * .24, x0 + w * .68, y0 + h * .30], fill=(36, 92, 62), width=3)
        d.line([x0 + w * .68, y0 + h * .30, x0 + w * .78, y0 + h * .18], fill=(36, 92, 62), width=3)
    elif key == "azores":
        d.rectangle([x0, y0, x1, y1], fill=(66, 84, 100))
        for i in range(8):
            xx = x0 + i * w / 7
            d.line([xx, y0, xx - w * .06, y0 + h * .42], fill=(120, 148, 164), width=1)
        d.rectangle([x0, y0 + h * .58, x1, y1], fill=(58, 94, 112))
        for i in range(4):
            yy = y0 + h * (.62 + i * .10)
            d.line([x0, yy, x1, yy], fill=(126, 168, 182), width=2)
        for i, xx in enumerate([.10, .42, .70]):
            d.rectangle([x0 + w * xx, y0 + h * .40, x0 + w * (xx + .20), y0 + h * .62], fill=(238, 232, 216))
            d.polygon([(x0 + w * (xx - .03), y0 + h * .40), (x0 + w * (xx + .10), y0 + h * .24),
                       (x0 + w * (xx + .23), y0 + h * .40)], fill=(150, 52, 38))
            d.rectangle([x0 + w * (xx + .05), y0 + h * .49, x0 + w * (xx + .11), y0 + h * .55], fill=(60, 76, 92))
        d.rectangle([x0 + w * .02, y0 + h * .70, x0 + w * .28, y0 + h * .88], fill=(220, 198, 62))
        d.rectangle([x0 + w * .02, y0 + h * .78, x0 + w * .28, y0 + h * .86], fill=(110, 122, 132))
        d.ellipse([x0 + w * .04, y0 + h * .84, x0 + w * .11, y0 + h * .96], fill=(24, 26, 30))
        d.ellipse([x0 + w * .20, y0 + h * .84, x0 + w * .27, y0 + h * .96], fill=(24, 26, 30))
    elif key == "drc":
        d.rectangle([x0, y0, x1, y1], fill=(206, 210, 174))
        d.polygon([(x0, y0 + h * .70), (x0 + w * .30, y0 + h * .38), (x0 + w * .56, y0 + h * .70)], fill=(80, 116, 72))
        d.polygon([(x0 + w * .32, y0 + h * .70), (x0 + w * .62, y0 + h * .30), (x1, y0 + h * .70)], fill=(58, 94, 62))
        for i in range(3):
            d.ellipse([x0 + w * (.08 + i * .10), y0 + h * .10, x0 + w * (.20 + i * .10), y0 + h * .24], fill=(90, 88, 84))
        for i, xx in enumerate([.18, .36, .54]):
            d.ellipse([x0 + w * xx, y0 + h * .54, x0 + w * (xx + .055), y0 + h * .62], fill=(40, 34, 30))
            d.line([x0 + w * (xx + .028), y0 + h * .61, x0 + w * (xx + .028), y0 + h * .80], fill=(40, 34, 30), width=3)
            d.line([x0 + w * (xx + .028), y0 + h * .66, x0 + w * (xx + .09), y0 + h * .58], fill=(130, 78, 40), width=4)
    elif key == "mi6":
        d.rectangle([x0, y0, x1, y1], fill=(48, 58, 74))
        d.rectangle([x0 + w * .12, y0 + h * .22, x0 + w * .34, y0 + h * .82], fill=(206, 198, 178))
        d.polygon([(x0 + w * .10, y0 + h * .22), (x0 + w * .23, y0 + h * .04),
                   (x0 + w * .36, y0 + h * .22)], fill=(150, 52, 42))
        d.ellipse([x0 + w * .17, y0 + h * .34, x0 + w * .29, y0 + h * .46], fill=(70, 78, 92))
        d.rectangle([x0 + w * .52, y0 + h * .22, x0 + w * .86, y0 + h * .56], fill=(30, 120, 96))
        for i in range(4):
            d.line([x0 + w * .52, y0 + h * (.28 + i * .07), x0 + w * .86, y0 + h * (.28 + i * .07)], fill=(190, 230, 210), width=1)
        d.polygon([(x0 + w * .66, y0 + h * .60), (x0 + w * .78, y0 + h * .82),
                   (x0 + w * .54, y0 + h * .82)], fill=(226, 70, 44))
        d.line([x0 + w * .66, y0 + h * .66, x0 + w * .66, y0 + h * .75], fill=(255, 255, 255), width=2)
    elif key == "tianwen":
        d.rectangle([x0, y0, x1, y1], fill=(16, 22, 40))
        for i in range(9):
            xx, yy = x0 + w * ((i * .37) % 1), y0 + h * ((i * .53) % 1)
            d.ellipse([xx, yy, xx + 1.5, yy + 1.5], fill=(230, 230, 210))
        d.ellipse([x0 + w * .08, y0 + h * .20, x0 + w * .46, y0 + h * .78], fill=(124, 120, 112))
        d.ellipse([x0 + w * .14, y0 + h * .26, x0 + w * .30, y0 + h * .40], fill=(100, 96, 90))
        d.rectangle([x0 + w * .48, y0 + h * .38, x0 + w * .72, y0 + h * .62], fill=(196, 200, 204))
        d.rectangle([x0 + w * .40, y0 + h * .42, x0 + w * .48, y0 + h * .58], fill=(44, 92, 148))
        d.rectangle([x0 + w * .72, y0 + h * .42, x0 + w * .80, y0 + h * .58], fill=(44, 92, 148))
        d.line([x0 + w * .60, y0 + h * .62, x0 + w * .48, y0 + h * .78], fill=(220, 190, 70), width=2)
        d.ellipse([x0 + w * .44, y0 + h * .74, x0 + w * .50, y0 + h * .82], fill=(220, 190, 70))
    elif key == "shark":
        d.rectangle([x0, y0, x1, y1], fill=(196, 220, 228))
        d.rectangle([x0, y0 + h * .52, x1, y1], fill=(30, 96, 120))
        for i in range(4):
            yy = y0 + h * (.60 + i * .09)
            d.arc([x0 - w * .1, yy, x0 + w * .5, yy + h * .12], 200, 340, fill=(210, 235, 240), width=2)
        d.polygon([(x0 + w * .42, y0 + h * .52), (x0 + w * .55, y0 + h * .20),
                   (x0 + w * .64, y0 + h * .52)], fill=(52, 58, 64))
        d.polygon([(x0 + w * .60, y0 + h * .55), (x0 + w * .92, y0 + h * .70),
                   (x0 + w * .60, y0 + h * .76)], fill=(230, 206, 150))
        d.line([x0 + w * .62, y0 + h * .66, x0 + w * .86, y0 + h * .70], fill=(150, 40, 34), width=2)
    elif key == "bondi":
        d.rectangle([x0, y0, x1, y1], fill=(206, 222, 230))
        d.rectangle([x0, y0 + h * .58, x1, y1], fill=(222, 198, 146))
        d.rectangle([x0, y0 + h * .52, x1, y0 + h * .60], fill=(36, 96, 122))
        d.rectangle([x0 + w * .18, y0 + h * .30, x0 + w * .50, y0 + h * .78], fill=(238, 232, 216))
        d.polygon([(x0 + w * .12, y0 + h * .30), (x0 + w * .34, y0 + h * .12),
                   (x0 + w * .56, y0 + h * .30)], fill=(120, 126, 132))
        d.rectangle([x0 + w * .62, y0 + h * .46, x0 + w * .70, y0 + h * .80], fill=(240, 238, 228))
        d.ellipse([x0 + w * .60, y0 + h * .34, x0 + w * .72, y0 + h * .46], fill=(226, 160, 54))
        d.ellipse([x0 + w * .63, y0 + h * .36, x0 + w * .69, y0 + h * .43], fill=(255, 240, 180))
    elif key == "france":
        d.rectangle([x0, y0, x1, y1], fill=(210, 220, 230))
        d.polygon([(x0 + w * .20, y0 + h * .84), (x0 + w * .44, y0 + h * .10),
                   (x0 + w * .48, y0 + h * .10), (x0 + w * .30, y0 + h * .84)], fill=(54, 58, 64))
        d.line([x0 + w * .30, y0 + h * .54, x0 + w * .40, y0 + h * .54], fill=(210, 220, 230), width=3)
        d.rectangle([x0 + w * .58, y0 + h * .30, x0 + w * .88, y0 + h * .74], fill=(112, 36, 44))
        d.rectangle([x0 + w * .62, y0 + h * .38, x0 + w * .84, y0 + h * .66], fill=(236, 232, 220))
        d.ellipse([x0 + w * .68, y0 + h * .44, x0 + w * .78, y0 + h * .54], fill=(150, 52, 44))
        d.rectangle([x0 + w * .68, y0 + h * .56, x0 + w * .80, y0 + h * .60], fill=(80, 86, 94))
    elif key == "doha":
        d.rectangle([x0, y0, x1, y1], fill=(54, 70, 86))
        for i, hh in enumerate([.30, .40, .26, .48, .34]):
            xx = x0 + w * (.08 + i * .17)
            d.rectangle([xx, y0 + h * (.82 - hh), xx + w * .10, y0 + h * .82], fill=(206, 196, 174))
        d.rectangle([x0, y0 + h * .82, x1, y1], fill=(28, 46, 60))
        d.line([x0 + w * .20, y0 + h * .18, x0 + w * .20, y0 + h * .82], fill=(220, 214, 198), width=2)
        d.rectangle([x0 + w * .20, y0 + h * .18, x0 + w * .34, y0 + h * .30], fill=(34, 120, 68))
        d.rectangle([x0 + w * .20, y0 + h * .30, x0 + w * .34, y0 + h * .42], fill=(238, 234, 222))
        d.rectangle([x0 + w * .20, y0 + h * .42, x0 + w * .34, y0 + h * .52], fill=(178, 42, 42))
        d.line([x0 + w * .62, y0 + h * .18, x0 + w * .62, y0 + h * .82], fill=(220, 214, 198), width=2)
        d.rectangle([x0 + w * .62, y0 + h * .18, x0 + w * .78, y0 + h * .42], fill=(30, 110, 64))
    elif key == "f1":
        d.rectangle([x0, y0, x1, y1], fill=(32, 42, 58))
        d.rectangle([x0, y0 + h * .70, x1, y1], fill=(58, 66, 78))
        for i in range(3):
            d.ellipse([x0 + w * (.52 + i * .13), y0 + h * (.08 + (i % 2) * .04),
                       x0 + w * (.60 + i * .13), y0 + h * (.16 + (i % 2) * .04)], fill=(224, 190, 70))
        # podium: P1 centre, P2 left, P3 right
        d.rectangle([x0 + w * .40, y0 + h * .58, x0 + w * .62, y0 + h * .82], fill=(210, 204, 188))
        d.rectangle([x0 + w * .18, y0 + h * .66, x0 + w * .40, y0 + h * .82], fill=(168, 164, 154))
        d.rectangle([x0 + w * .62, y0 + h * .70, x0 + w * .84, y0 + h * .82], fill=(168, 164, 154))
        # winning car on the top step
        d.polygon([(x0 + w * .42, y0 + h * .56), (x0 + w * .58, y0 + h * .50),
                   (x0 + w * .64, y0 + h * .54), (x0 + w * .62, y0 + h * .60),
                   (x0 + w * .44, y0 + h * .62)], fill=(178, 42, 38))
        d.rectangle([x0 + w * .48, y0 + h * .47, x0 + w * .55, y0 + h * .53], fill=(38, 42, 50))
        d.ellipse([x0 + w * .45, y0 + h * .58, x0 + w * .51, y0 + h * .64], fill=(20, 20, 24))
        d.ellipse([x0 + w * .57, y0 + h * .56, x0 + w * .63, y0 + h * .62], fill=(20, 20, 24))
        # checkered flag
        d.rectangle([x0 + w * .76, y0 + h * .22, x0 + w * .94, y0 + h * .52], fill=(240, 236, 222))
        for i in range(2):
            for j in range(2):
                if (i + j) % 2 == 0:
                    d.rectangle([x0 + w * (.76 + i * .09), y0 + h * (.22 + j * .15),
                                 x0 + w * (.85 + i * .09), y0 + h * (.37 + j * .15)], fill=(20, 20, 24))
        d.line([x0 + w * .94, y0 + h * .22, x0 + w * .94, y0 + h * .58], fill=(210, 204, 188), width=2)
    elif key == "encrypt":
        d.rectangle([x0, y0, x1, y1], fill=(22, 34, 50))
        for i in range(5):
            d.line([x0, y0 + h * (.20 + i * .14), x1, y0 + h * (.20 + i * .14)], fill=(38, 62, 86), width=1)
        d.arc([x0 + w * .30, y0 + h * .10, x0 + w * .70, y0 + h * .48], 180, 360, fill=(210, 190, 90), width=4)
        d.rounded_rectangle([x0 + w * .28, y0 + h * .34, x0 + w * .72, y0 + h * .78], radius=4, fill=(210, 190, 90))
        d.ellipse([x0 + w * .46, y0 + h * .48, x0 + w * .54, y0 + h * .56], fill=(24, 34, 50))
        d.polygon([(x0 + w * .48, y0 + h * .55), (x0 + w * .52, y0 + h * .55),
                   (x0 + w * .51, y0 + h * .66), (x0 + w * .49, y0 + h * .66)], fill=(24, 34, 50))
        d.polygon([(x0 + w * .74, y0 + h * .20), (x0 + w * .90, y0 + h * .48),
                   (x0 + w * .58, y0 + h * .48)], fill=(178, 42, 38))
        d.line([x0 + w * .74, y0 + h * .27, x0 + w * .74, y0 + h * .38], fill=(255, 255, 255), width=2)
    else:
        d.rectangle([x0, y0, x1, y1], fill=(180, 190, 196))


# ---------------------------------------------------------------- data
LEADS = [
    dict(num="1", cap="COMMANDERS", region="MIDDLE EAST", scene="gaza",
         kick="GAZA · AIRSTRIKE · AP 6 DEC",
         head="Israel kills Hamas\nmilitary chief + 3",
         why="WHY IT MATTERS: Hamas's chain of command is decapitated.",
         status="CONFIRMED", source="AP · 6 Dec"),
    dict(num="2", cap="47 SEATS", region="MIDDLE EAST", scene="israel",
         kick="ISRAEL · GOVT FORMED · AP 6 DEC",
         head="Eisenkot: 38th govt\n47 seats; caretaker",
         why="WHY IT MATTERS: Told Herzog; emergency minority; vote in 7 days.",
         status="CONFIRMED", source="AP / Reuters · 6 Dec"),
    dict(num="3", cap="RESULT", region="AFRICA", scene="gambia",
         kick="GAMBIA · IEC RESULT · REUTERS 6 DEC",
         head="Barrow wins 3rd\nterm: 39.25%",
         why="WHY IT MATTERS: Darboe 34.50%; turnout 68.8%.",
         status="CONFIRMED", source="Reuters / AP · 6 Dec"),
    dict(num="4", cap="INJURED", region="EUROPE", scene="azores",
         kick="AZORES · 03:40 UTC · AL JAZEERA 6 DEC",
         head="Azores floods\nsweep cars; 5 hurt",
         why="WHY IT MATTERS: Atlantic storms are growing more violent.",
         status="CONFIRMED", source="Al Jazeera / AFP · 6 Dec"),
]

MIDS = [
    dict(num="5", region="MIDDLE EAST", scene="hormuz",
         kick="HORMUZ · IRGC CLAIM · AL JAZEERA 6 DEC", head="IRGC: 5 tankers\nablaze in Hormuz",
         why="WHY IT MATTERS: A fifth of world oil rides this strait.", status="CLAIM", source="IRGC claim / Al Jazeera · 6 Dec"),
    dict(num="6", region="AFRICA", scene="drc",
         kick="DRC · AL JAZEERA 6 DEC", head="Rebels near Uvira;\nfamilies flee",
         why="WHY IT MATTERS: another city may fall.", status="REPORTED", source="Al Jazeera · 6 Dec"),
    dict(num="7", region="EUROPE", scene="mi6",
         kick="UK · SKY NEWS 6 DEC", head="MI6 warns of\nAI Russian lies",
         why="WHY IT MATTERS: elections face AI fakery.", status="REPORTED", source="Sky News / Reuters · 6 Dec"),
    dict(num="8", region="ASIA", scene="tianwen",
         kick="CHINA · CCTV 6 DEC", head="Tianwen-2\nsamples asteroid",
         why="WHY IT MATTERS: China's first asteroid return.", status="CONFIRMED", source="CCTV · 6 Dec"),
    dict(num="9", region="OCEANIA", scene="shark",
         kick="AUSTRALIA · 13:05 AEDT", head="Shark attack:\nremains found",
         why="WHY IT MATTERS: a second fatal NSW scare.", status="CONFIRMED", source="Guardian · 6 Dec"),
    dict(num="10", region="EUROPE", scene="france",
         kick="FRANCE · AL JAZEERA 6 DEC", head="France halves\nRussian visas",
         why="WHY IT MATTERS: Schengen tightens for Russians.", status="CONFIRMED", source="Al Jazeera / AFP · 6 Dec"),
    dict(num="11", region="MIDEAST", scene="doha",
         kick="DOHA · STRAITS TIMES 6 DEC", head="Iran, Saudi FMs\nmeet in Doha",
         why="WHY IT MATTERS: Gulf rivals talk amid strikes.", status="REPORTED", source="Straits Times · 6 Dec"),
    dict(num="12", region="MIDEAST", scene="f1",
         kick="ABU DHABI · RESULT · F1 6 DEC", head="F1 Abu Dhabi:\nVerstappen wins",
         why="WHY IT MATTERS: Piastri +1.672s; Antonelli P3; Hadjar P8.", status="CONFIRMED", source="Formula1.com · 6 Dec"),
    dict(num="13", region="AMERICAS", scene="tornado",
         kick="ARKANSAS · CNN/NWS 6 DEC", head="Arkansas EF3\ntornado: 36 hurt",
         why="WHY IT MATTERS: 200+ buildings hit; emergency declared.", status="CONFIRMED", source="CNN / NWS · 6 Dec"),
]

BRIEFS = [
    ("01", "Machado convoy", "Straits Times 6 Dec"),
    ("02", "WHO: cannabis", "Guardian 6 Dec"),
    ("03", "StanChart outage", "Straits Times 6 Dec"),
    ("04", "Merz: antisemitism", "JPost 6 Dec"),
    ("05", "Quneitra arrests", "Arab News 6 Dec"),
    ("06", "Korea nominee sorry", "SCMP 6 Dec"),
    ("07", "Houthi drones", "Arab News 6 Dec"),
    ("08", "Aussie swim gold", "Guardian 6 Dec"),
    ("09", "Channel: 2 dead", "Arab News 6 Dec"),
    ("10", "CTP 40.3%, 25/50", "AFP 6 Dec"),
    ("11", "Amami quake M6.4", "JMA 6 Dec"),
    ("12", "Queensland >40°C", "ABC 6 Dec"),
    ("13", "Bethlehem tree lit", "Al Jazeera 6 Dec"),
    ("14", "NYC chef march", "Al Jazeera 6 Dec"),
    ("15", "Asia-Pacific water", "Dawn 6 Dec"),
    ("16", "Canada: Concacaf", "Sportsnet 6 Dec"),
    ("17", "Beirut: 80 hurt", "Haaretz 6 Dec"),
    ("18", "Boat: 2 dead", "Nine 6 Dec"),
    ("19", "Albanese: 2028 run", "Guardian 6 Dec"),
    ("20", "Bondi: one year on", "JPost 6 Dec"),
    ("21", "AI vs encryption", "Straits Times 6 Dec"),
    ("22", "Sun: F-16 friendly fire", "AP 6 Dec"),
    ("23", "Schumer: no 2028 run", "NYT 6 Dec"),
]

BIGNUMS = [
    ("47", "EISENKOT SEATS", "CONFIRMED"),
    ("39.25%", "GAMBIA BARROW", "CONFIRMED"),
    ("+1.672s", "F1 MARGIN", "CONFIRMED"),
    ("36", "TORNADO HURT", "CONFIRMED"),
    ("4", "HAMAS CHIEFS", "CONFIRMED"),
]

# approximate lon/lat for map pins 1..13, with leader offsets for crowded areas
PINS = [
    (1, 34.5, 31.4), (2, 35.2, 31.8), (3, -16, 13), (4, -25, 38),
    (5, 56, 27), (6, 29, -2), (7, 0, 51.5), (8, 105, 35),
    (9, 150, -33), (10, 2, 47), (11, 51, 25), (12, 54, 24),
    (13, -94.5, 36.2),
]
PIN_OFF = {1: (-16, -12), 2: (14, 6), 3: (8, 5), 5: (14, -12),
           6: (-8, -5), 7: (-8, -5), 9: (8, 6), 10: (8, 5),
           11: (-18, 10), 12: (16, 12)}

TL_EVENTS = [
    ("00:00", "IRGC tanker claim"),
    ("03:40", "Azores floods"),
    ("04:59", "Doha FMs meet"),
    ("14:30", "F1 finish"),
    ("17:08", "Gambia IEC result"),
    ("20:00", "Eisenkot tells Herzog"),
]


# ---------------------------------------------------------------- canvas
img = Image.new("RGB", (W, H), BG)
d = ImageDraw.Draw(img)
d.rectangle([0, 0, W, 5], fill=RED)

# ================================================================ header
fd = font(F_DATE, 64)
T(d, M, 0, "SUNDAY ", fd, RED, "date-sunday", floor=40)
sw = tw("SUNDAY ", fd)
T(d, M + sw, 0, "6 DECEMBER 2026", fd, INK, "date", floor=40)
T(d, M, 60, "THE WORLD IN ONE IMAGE · 4 LEADS · 9 MID · 23 BRIEFS",
  font(F_SEMI, 14), MUT, "mast", floor=10)
T(d, W - M, 60, "36 STORIES · ALL 6 DEC", font(F_BOLD, 14), RED, "mast-right", anchor="rt", floor=10)
d.rectangle([M, 78, W - M, 80], fill=INK)

# explicit date-check box
d.rounded_rectangle([M, 84, W - M, 126], radius=3, fill=(243, 226, 217), outline=(196, 128, 108))
d.rectangle([M, 84, M + 5, 126], fill=RED)
T(d, M + 12, 89, "DATE CHECK", font(F_BOLD, 12), RED, "datecheck-title", floor=8)
T(d, M + 108, 86,
  "Dropped: Reko Diq mine siege (Sat 5 Dec) and Waltz-for-Trump brief (Fri 4 Dec).",
  font(F_MED, 10), INK, "datecheck-1", floor=7)
T(d, M + 108, 100,
  "Every story here is verified Sunday 6 Dec 2026, with a named source and local date.",
  font(F_MED, 10), INK, "datecheck-2", floor=7)
d.rectangle([M, 130, W - M, 131], fill=LINE)

# ================================================================ leads 2x2
LEAD_Y = 134
LEAD_W = (W - 2 * M - 6) // 2
LEAD_H = 116
LEAD_GAP = 4
for i, lead in enumerate(LEADS):
    col, row = i % 2, i // 2
    x = M + col * (LEAD_W + LEAD_GAP)
    y = LEAD_Y + row * (LEAD_H + LEAD_GAP)
    cards.append({"tag": f"lead{i}", "x": x, "y": y, "x1": x + LEAD_W, "y1": y + LEAD_H})
    d.rounded_rectangle([x, y, x + LEAD_W, y + LEAD_H], radius=4, fill=CARD, outline=LINE)
    scene(d, lead["scene"], x + 1, y + 1, x + 121, y + LEAD_H - 1)
    d.rectangle([x + 1, y + 1, x + 121, y + 3], fill=RED if lead["status"] == "CLAIM" else BLUE)
    # number badge on the illustration
    d.rounded_rectangle([x + 8, y + 8, x + 40, y + 38], radius=3, fill=INK)
    T(d, x + 13, y + 9, lead["num"], font(F_CB, 24), (255, 253, 248), f"lead{i}-num", floor=18)
    chip(d, x + 8, y + LEAD_H - 19, lead["region"], INK, (255, 253, 248), f"lead{i}-region", pad=3, floor=6)
    tx = x + 128
    twid = x + LEAD_W - 8 - tx
    T(d, tx, y + 2, lead["kick"], font(F_BOLD, 9), BLUE, f"lead{i}-kick", floor=7)
    fh, hl = fit(lead["head"], F_CB, 40, 40, twid, 2)
    TL(d, tx, y + 12, hl, fh, INK, f"lead{i}-head", 42, floor=40)
    T(d, tx, y + 96, lead["why"], font(F_BOLD, 8), MUT, f"lead{i}-why", floor=7)
    stw = chip(d, tx, y + 105, lead["status"], RED if lead["status"] == "CLAIM" else BLUE,
               (255, 253, 248), f"lead{i}-status", pad=3, floor=6)
    T(d, tx + stw + 5, y + 105, lead["source"], font(F_MED, 8), MUT,
      f"lead{i}-source", floor=7)

# ================================================================ data band
BAND_Y = 374
BAND_H = 64
d.rounded_rectangle([M, BAND_Y, W - M, BAND_Y + BAND_H], radius=4, fill=(232, 226, 210), outline=LINE)
# world map
mx0, my0, mx1, my1 = M + 6, BAND_Y + 16, M + 6 + 548, BAND_Y + BAND_H - 4
mapw, maph = mx1 - mx0, my1 - my0
d.rectangle([mx0, my0, mx1, my1], fill=(214, 224, 224))
# stylised land masses (lon/lat rectangles/polygons)
def ll(lon, lat):
    return (mx0 + (lon + 180) / 360 * mapw, my0 + (90 - lat) / 180 * maph)
land = [
    [(-168, 68), (-52, 70), (-52, 12), (-82, 8), (-105, 22), (-125, 30), (-168, 55)],
    [(-82, 12), (-35, 8), (-35, -55), (-68, -55), (-75, -20)],
    [(-10, 36), (40, 38), (50, 30), (30, 12), (10, 36)],
    [(-18, 36), (50, 36), (52, -35), (10, -35), (-18, 5)],
    [(40, 70), (180, 70), (180, 5), (100, 0), (60, 20), (40, 50)],
    [(110, -10), (155, -10), (155, -44), (112, -44)],
    [(-180, -65), (180, -65), (180, -90), (-180, -90)],
]
for poly in land:
    d.polygon([ll(a, b) for a, b in poly], fill=(150, 176, 150))
T(d, mx0 + 4, BAND_Y + 5, "WORLD · 13 CARD STORIES · NUMBERED PINS", font(F_BOLD, 7), BLUE, "map-label", floor=6)
for n, lon, lat in PINS:
    tx0, ty0 = ll(lon, lat)
    dx, dy = PIN_OFF.get(n, (0, 0))
    px, py = tx0 + dx, ty0 + dy
    if dx or dy:
        d.line([tx0, ty0, px, py], fill=(255, 253, 248), width=1)
        d.ellipse([tx0 - 1, ty0 - 1, tx0 + 1, ty0 + 1], fill=RED if n <= 4 else INK)
    d.ellipse([px - 6, py - 6, px + 6, py + 6], fill=RED if n <= 4 else INK)
    d.ellipse([px - 6, py - 6, px + 6, py + 6], outline=(255, 253, 248))
    T(d, px - 3, py - 5, str(n), font(F_BOLD, 6), (255, 253, 248), f"pin{n}", floor=5)

# big numbers strip
bx0 = mx1 + 14
bwid = W - M - 6 - bx0
for i, (num, label, tag) in enumerate(BIGNUMS):
    x = bx0 + i * bwid / len(BIGNUMS)
    T(d, x, BAND_Y + 5, num, font(F_CB, 23), RED, f"bignum{i}", floor=18)
    T(d, x, BAND_Y + 36, label, font(F_BOLD, 6), MUT, f"bignumlabel{i}", floor=5)
    T(d, x, BAND_Y + 46, tag, font(F_BOLD, 6), BLUE, f"bignumtag{i}", floor=5)

# ================================================================ mid cards 3x3
MID_Y = 442
MID_W = 320
MID_H = 94
MID_GX = 10
MID_GY = 1
for i, mid in enumerate(MIDS):
    col, row = i % 3, i // 3
    x = M + col * (MID_W + MID_GX)
    y = MID_Y + row * (MID_H + MID_GY)
    cards.append({"tag": f"mid{i}", "x": x, "y": y, "x1": x + MID_W, "y1": y + MID_H})
    d.rounded_rectangle([x, y, x + MID_W, y + MID_H], radius=3, fill=CARD, outline=LINE)
    scene(d, mid["scene"], x + 1, y + 1, x + 79, y + MID_H - 1)
    d.rectangle([x + 1, y + 1, x + 79, y + 3], fill=RED if row % 2 == 0 else BLUE)
    d.rounded_rectangle([x + 6, y + 6, x + 30, y + 26], radius=2, fill=INK)
    T(d, x + 10, y + 7, mid["num"], font(F_CB, 15), (255, 253, 248), f"mid{i}-num", floor=10)
    chip(d, x + 6, y + MID_H - 15, mid["region"], INK, (255, 253, 248), f"mid{i}-region", pad=2, floor=5)
    tx = x + 86
    twid = x + MID_W - 6 - tx
    T(d, tx, y + 2, mid["kick"], font(F_BOLD, 7), BLUE, f"mid{i}-kick", floor=6)
    fh, hl = fit(mid["head"], F_COND, 32, 32, twid, 2)
    TL(d, tx, y + 11, hl, fh, INK, f"mid{i}-head", 30, floor=32)
    T(d, tx, y + 75, mid["why"], font(F_BOLD, 6), MUT, f"mid{i}-why", floor=5)
    stw = chip(d, tx, y + 83, mid["status"], RED if mid["status"] == "SCHEDULED" else BLUE,
               (255, 253, 248), f"mid{i}-status", pad=2, floor=5)
    T(d, tx + stw + 3, y + 83, mid["source"], font(F_MED, 7), MUT,
      f"mid{i}-source", floor=6)

# ================================================================ briefs
BRIEF_Y = 730
ROWH = 30
COLW = 320
CGAP = 10
for i, (num, text, src) in enumerate(BRIEFS):
    col, row = i % 3, i // 3
    x = M + col * (COLW + CGAP)
    y = BRIEF_Y + row * ROWH
    if row:
        d.rectangle([x, y - 1, x + COLW, y], fill=LINE)
    T(d, x, y + 3, num, font(F_BOLD, 9), RED, f"brief{i}-num", floor=7)
    ftxt = font(F_COND, 30)
    T(d, x + 20, y, text, ftxt, INK, f"brief{i}-text", floor=30)
    T(d, x + COLW, y + 5, src, font(F_MED, 7), MUT, f"brief{i}-src", anchor="rt", floor=6)
    if tw(text, ftxt) > COLW - 20 - tw(src, font(F_MED, 7)) - 6:
        warnings.append(f"BRIEF {text!r} may collide with {src!r}")

# ================================================================ UTC timeline
TL_Y = 974
d.rectangle([M, TL_Y, W - M, TL_Y + 1], fill=INK)
T(d, M, TL_Y + 5, "UTC TIMELINE · SUNDAY 6 DEC 2026", font(F_BOLD, 9), BLUE, "timeline-label", floor=7)
axis_x0, axis_x1 = M + 8, W - M - 8
axis_y = TL_Y + 26
d.line([axis_x0, axis_y, axis_x1, axis_y], fill=MUT, width=1)
for i in range(7):
    hh = i * 4
    xx = axis_x0 + (axis_x1 - axis_x0) * hh / 24
    d.line([xx, axis_y - 3, xx, axis_y + 3], fill=MUT, width=1)
    T(d, xx - 7, axis_y + 5, f"{hh:02d}", font(F_MED, 7), MUT, f"timeline-hour{hh}", floor=6)
for i, (t, label) in enumerate(TL_EVENTS):
    hh, mm = map(int, t.split(":"))
    xx = axis_x0 + (axis_x1 - axis_x0) * (hh + mm / 60) / 24
    up = i % 2 == 0
    d.ellipse([xx - 3, axis_y - 3, xx + 3, axis_y + 3], fill=RED)
    ly = axis_y - 14 if up else axis_y + 17
    lab = f"{t} {label}"
    lf = font(F_BOLD, 6)
    lx = min(max(xx - tw(lab, lf) / 2, M), W - M - tw(lab, lf))
    T(d, lx, ly, lab, lf, INK, f"timeline-event{i}", floor=5)

# ================================================================ save
out_png = HERE / "entry.png"
img.save(out_png, optimize=True)
img.resize((300, 300), Image.LANCZOS).save(HERE / "preview300.png", optimize=True)
layout = {"size": [W, H], "items": records, "warnings": warnings,
          "cards": cards, "counts": {"leads": len(LEADS), "mids": len(MIDS),
                                      "briefs": len(BRIEFS), "stories": len(LEADS) + len(MIDS) + len(BRIEFS)}}
with open(HERE / "layout.json", "w") as f:
    json.dump(layout, f, indent=1)
if warnings:
    print("\n".join(warnings))
print(f"wrote {out_png} — {layout['counts']}")
