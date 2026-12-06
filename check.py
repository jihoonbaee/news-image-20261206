"""Structural checks for the Entry 2 layout (run after render.py)."""
import json
import re

D = json.load(open('layout.json'))
items, cards = D['items'], {c['tag']: c for c in D['cards']}
errs = []


def card_of(tag):
    m = re.match(r'(lead|mid|brief)(\d+)', tag)
    return cards.get(m.group(1) + m.group(2)) if m else None


def area(a, b):
    x = max(0, min(a['x1'], b['x1']) - max(a['x'], b['x']))
    y = max(0, min(a['y1'], b['y1']) - max(a['y'], b['y']))
    return x * y


for r in items:
    if r['x'] < 0 or r['y'] < 0 or r['x1'] > 1024 or r['y1'] > 1024:
        errs.append(f"OUT {r['tag']} {r['text'][:40]!r}")
    if r['size'] < r['floor']:
        errs.append(f"SMALL {r['tag']} {r['size']}<{r['floor']}")
    c = card_of(r['tag'])
    if c and not r['tag'].endswith(('-num', '-region')):
        if r['x'] < c['x'] + 1 or r['y'] < c['y'] + 1 or r['x1'] > c['x1'] - 1 or r['y1'] > c['y1'] - 1:
            errs.append(f"CARD {r['tag']} {r['text'][:30]!r} outside {c['tag']}")
    if r['tag'].startswith('brief'):
        i = int(r['tag'].split('-')[0][5:])
        left = 20 + (i % 3) * 330
        if r['tag'].endswith('-text') and not (left <= r['x'] and r['x1'] <= left + 320):
            errs.append(f"BRIEF-BOUND {r['tag']} {r['x']},{r['x1']}")

for i, a in enumerate(items):
    for b in items[i + 1:]:
        if a['tag'] != b['tag'] and area(a, b) > 0:
            errs.append(f"OVERLAP {a['tag']} <> {b['tag']} area={area(a,b)}")

for e in errs:
    print(e)
print('records', len(items), 'errors', len(errs), 'warnings', len(D['warnings']))
raise SystemExit(1 if errs else 0)
