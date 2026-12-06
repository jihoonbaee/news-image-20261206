#!/usr/bin/env python3
"""Deterministic 1024x1024 world-news page for Sunday 6 December 2026.

Every string is drawn through T(), which records its ink box.  check.py uses
those boxes to prove that nothing overflows, collides or drops below the
legibility floor.  No clock, no randomness, no network.
"""
import json
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
M = 22

BG = (247, 243, 234)
INK = (15, 16, 19)
RED = (158, 26, 22)
BLUE = (20, 52, 88)
MUT = (40, 42, 48)
LINE = (190, 181, 164)
PALE = (238, 231, 216)
CARD = (255, 253, 248)

FD = "/usr/share/fonts/truetype/noto/"
F_DATE = FD + "NotoSansDisplay-CondensedBlack.ttf"
F_BLACK = FD + "NotoSansDisplay-Black.ttf"
F_BOLD = FD + "NotoSansDisplay-Bold.ttf"
F_SEMI = FD + "NotoSansDisplay-SemiBold.ttf"
F_MED = FD + "NotoSansDisplay-Medium.ttf"
F_REG = FD + "NotoSansDisplay-Regular.ttf"
F_COND = FD + "NotoSansDisplay-CondensedSemiBold.ttf"

_fonts = {}
records = []
warnings = []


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
        if len(parts) <= maxlines:
            for size in range(hi, lo - 1, -1):
                f = font(path, size)
                if all(tw(part, f) <= maxw for part in parts):
                    return f, parts
            f = font(path, lo)
            parts = [wrap(part, f, maxw)[0] if wrap(part, f, maxw) else part for part in parts]
            return f, parts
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


def T(d, x, y, s, f, fill, tag, anchor="la", floor=12):
    d.text((x, y), s, font=f, fill=fill, anchor=anchor)
    x0, y0, x1, y1 = d.textbbox((x, y), s, font=f, anchor=anchor)
    records.append({"tag": tag, "text": s, "size": f.size, "x": x0, "y": y0,
                    "x1": x1, "y1": y1, "floor": floor})
    return y1


def TL(d, x, y, lines, f, fill, tag, lh, floor=12):
    for i, ln in enumerate(lines):
        T(d, x, y + i * lh, ln, f, fill, f"{tag}-{i}", floor=floor)


# ---------------------------------------------------------------- data
LEADS = [
    {
        "num": "27",
        "cap": "YASHAR SEATS",
        "kick": "ISRAEL \u00b7 DEADLINE 23:59 JERUSALEM \u00b7 AL JAZEERA 6 DEC",
        "head": "Eisenkot's 27-seat bloc\nfaces Israel's midnight deadline",
        "sent": "Eisenkot expected to tell Herzog today he can form a government.",
    },
    {
        "num": "80",
        "cap": "TROOPS HURT",
        "kick": "LEBANON \u00b7 04:19 BEIRUT \u00b7 AL JAZEERA 6 DEC",
        "head": "Hezbollah protests wound\n80 Lebanese troops",
        "sent": "A grenade hit troops as Hezbollah protested over disarmament.",
    },
    {
        "num": "8",
        "cap": "HOSTAGES KILLED",
        "kick": "PAKISTAN \u00b7 08:51 PKT \u00b7 BBC 6 DEC",
        "head": "Pakistan: 8 killed at Reko Diq,\nall attackers dead",
        "sent": "One Australian, two South Africans and five Pakistanis died at the mine.",
    },
]

MIDS = [
    ("DRC \u00b7 AL JAZEERA 6 DEC", "Rebels near Uvira; families flee"),
    ("PORTUGAL \u00b7 AZORES 6 DEC", "Azores floods hurt 5\ndozens displaced"),
    ("UK \u00b7 SKY NEWS 6 DEC", "MI6 warns of AI\nand Russian lies"),
    ("CHINA \u00b7 CCTV 09:31 CST", "China's Tianwen-2 samples an asteroid"),
    ("AUSTRALIA \u00b7 13:05 AEDT", "NSW shark attack:\nremains found"),
    ("AUSTRALIA \u00b7 13:47 AEDT", "Bondi marks attack anniversary"),
    ("FRANCE \u00b7 AL JAZEERA 6 DEC", "France cuts Russian\ntourist visas in 2027"),
    ("MIDEAST \u00b7 DOHA 6 DEC", "Iran, Saudi FMs meet in Doha"),
    ("US \u00b7 THESTREET 6 DEC", "Wall Street opens 23-hour trading"),
]

BRIEFS = [
    "WHO links cannabis to cancer",
    "StanChart digital outage",
    "Merz condemns antisemitism",
    "Syria arrests five in 2013 massacre",
    "Korea nominee sorry to Singapore",
    "Hong Kong opens Kowloon bypass",
    "Tszyu wins chaotic US debut",
    "Houthi drones downed over Riyadh",
    "Aussie swimmers win world gold",
    "UN warns Asia-Pacific on water",
    "Waltz vows to fight for Trump",
    "Bethlehem tree lit in troubled times",
]


# ---------------------------------------------------------------- canvas
img = Image.new("RGB", (W, H), BG)
d = ImageDraw.Draw(img)
d.rectangle([0, 0, W, 6], fill=RED)

# ================================================================ header
fd = font(F_DATE, 64)
sunday = "SUNDAY "
d.text((M, 4), sunday, font=fd, fill=RED)
sw = tw(sunday, fd)
T(d, M, 4, sunday, fd, RED, "date-sunday", floor=40)
T(d, M + sw, 4, "6 DECEMBER 2026", fd, INK, "date", floor=40)
T(d, M, 74, "THE WORLD IN ONE IMAGE \u00b7 3 LEADS \u00b7 9 MID \u00b7 12 BRIEFS",
  font(F_SEMI, 19), MUT, "mast", floor=12)
T(d, W - M, 74, "24 STORIES", font(F_BOLD, 19), RED, "mast-right", anchor="ra", floor=12)
d.rectangle([M, 100, W - M, 103], fill=INK)

# ================================================================ leads
LEAD_Y = 106
LEAD_H = 140
for i, lead in enumerate(LEADS):
    y = LEAD_Y + i * LEAD_H
    T(d, M, y + 12, lead["num"], font(F_BLACK, 58), RED, f"lead{i}-num", floor=40)
    T(d, M, y + 78, lead["cap"], font(F_MED, 13), MUT, f"lead{i}-cap", floor=10)
    d.rectangle([136, y + 4, 138, y + 136], fill=LINE)
    x = 150
    right = W - M
    T(d, x, y + 2, lead["kick"], font(F_BOLD, 16), BLUE, f"lead{i}-kick", floor=12)
    fh, hl = fit(lead["head"], F_BLACK, 40, 36, right - x, 2)
    TL(d, x, y + 20, hl, fh, INK, f"lead{i}-head", 42, floor=32)
    T(d, x, y + 108, lead["sent"], font(F_REG, 24), INK, f"lead{i}-sent", floor=16)
    if i < 2:
        d.rectangle([150, y + LEAD_H, right, y + LEAD_H + 1], fill=LINE)

# ================================================================ mids
MID_Y = 530
MID_H = 92
MID_W = 320
gap = 10
for i, (kick, head) in enumerate(MIDS):
    col = i % 3
    row = i // 3
    x = M + col * (MID_W + gap)
    y = MID_Y + row * MID_H
    d.rectangle([x, y, x + MID_W, y + MID_H - 2], fill=CARD)
    d.rectangle([x, y, x + MID_W, y + 2], fill=BLUE if row % 2 == 0 else RED)
    T(d, x + 8, y + 2, kick, font(F_BOLD, 12), RED, f"mid{i}-kick", floor=8)
    fh, hl = fit(head, F_SEMI, 32, 28, MID_W - 16, 2)
    TL(d, x + 8, y + 14, hl, fh, INK, f"mid{i}-head", 33, floor=24)

# ================================================================ briefs
BRIEF_Y = 812
d.rectangle([M, 808, W - M, 809], fill=LINE)
colw = (W - 2 * M - 24) // 2
for i, brief in enumerate(BRIEFS):
    col = i % 2
    row = i // 2
    x = M + col * (colw + 24)
    y = BRIEF_Y + row * 33
    d.ellipse([x, y + 9, x + 6, y + 15], fill=RED)
    f = font(F_COND, 32)
    if tw(brief, f) > colw - 18:
        warnings.append(f"BRIEF {brief!r}: {tw(brief, f):.0f} > {colw - 18}")
    T(d, x + 14, y, brief, f, INK, f"brief{i}", floor=24)

# ================================================================ save
img.save("entry.png", optimize=True)
json.dump({"size": [W, H], "items": records, "warnings": warnings},
          open("layout.json", "w"), indent=1)
if warnings:
    print("\n".join(warnings))
print("wrote entry.png")
