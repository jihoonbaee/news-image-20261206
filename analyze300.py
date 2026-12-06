"""300px legibility gate for the Sunday 6 December 2026 news page.

The page is judged at 300x300, so every title is downsampled to that size and
checked for ink contrast (stddev) and for a visible background margin around
the glyphs.  Non-title records (nums, chips, sources) are reported separately
because a 5px chip is not a headline.
"""
import re
import sys

import json
from PIL import Image, ImageStat

D = json.load(open('layout.json'))
im = Image.open('entry.png').convert('L')
sm = im.resize((300, 300), Image.LANCZOS)
items = D['items']


def region(r, pad=4):
    x0 = max(0, round((r['x'] - pad) * 300 / 1024))
    y0 = max(0, round((r['y'] - pad) * 300 / 1024))
    x1 = min(300, round((r['x1'] + pad) * 300 / 1024))
    y1 = min(300, round((r['y1'] + pad) * 300 / 1024))
    if x1 <= x0:
        x1 = x0 + 1
    if y1 <= y0:
        y1 = y0 + 1
    return sm.crop((x0, y0, x1, y1))


def ink_margins(crop):
    """Gaps in 300px pixels between the dark ink and each crop edge."""
    w, h = crop.size
    px = crop.load()
    xs, ys = [], []
    for y in range(h):
        for x in range(w):
            if px[x, y] < 120:
                xs.append(x)
                ys.append(y)
    if not xs:
        return (0, 0, 0, 0)
    return (min(xs), min(ys), w - 1 - max(xs), h - 1 - max(ys))


TITLES = {
    'date': lambda t: t in ('date', 'date-sunday'),
    'lead': lambda t: re.fullmatch(r'lead\d+-head-\d+', t) is not None,
    'mid': lambda t: re.fullmatch(r'mid\d+-head-\d+', t) is not None,
    'brief': lambda t: re.fullmatch(r'brief\d+-text', t) is not None,
}
FLOOR_STD = {'date': 60, 'lead': 55, 'mid': 40, 'brief': 40}
CHECK_MARGIN = {'date': False, 'lead': True, 'mid': True, 'brief': True}

ok = True
for name, match in TITLES.items():
    rs = [r for r in items if match(r['tag'])]
    stats = []
    for r in rs:
        crop = region(r)
        st = ImageStat.Stat(crop)
        left, top, right, bottom = ink_margins(crop)
        hmargin = min(left, right)
        stats.append((st.stddev[0], hmargin, r))
    lo = min(stats, key=lambda s: s[0])
    lm = min(stats, key=lambda s: s[1])
    margin_ok = (not CHECK_MARGIN[name]) or lm[1] >= 1
    verdict = 'PASS' if lo[0] >= FLOOR_STD[name] and margin_ok else 'FAIL'
    if verdict == 'FAIL':
        ok = False
    note = f"h-margin min={lm[1]}px" if CHECK_MARGIN[name] else "page edge (std only)"
    print(f"{name:5s} n={len(rs):2d}  std min={lo[0]:5.1f} "
          f"(floor {FLOOR_STD[name]})  {note}  {verdict}")
    print(f"      dimmest: {lo[2]['text'][:42]!r} @ {lo[0]:.1f}")
    if CHECK_MARGIN[name]:
        print(f"      tightest: {lm[2]['text'][:42]!r} @ {lm[1]}px")

# non-title contrast, reported but not gated
for name, match in {
    'num': lambda t: t.endswith('-num'),
    'chip': lambda t: t.endswith('-region') or t.endswith('-status'),
    'source': lambda t: t.endswith('-source') or t.endswith('-src'),
}.items():
    ss = [ImageStat.Stat(region(r, 1)).stddev[0]
          for r in items if match(r['tag'])]
    if ss:
        print(f"{name:5s} n={len(ss):2d}  std min={min(ss):4.1f} avg={sum(ss)/len(ss):4.1f}")

print('300PX GATE:', 'PASS' if ok else 'FAIL')
sys.exit(0 if ok else 1)
