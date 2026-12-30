"""ข้อ 6 — No direction shows three triangles in a triangle. The answer is the option number.

``check`` looks along many directions; o names the options."""
from itertools import product

PARAMS = {'o': ['front', 'below', 'edge', 'triangle', 'above']}
ANSWER = 4
VARIANTS = [{'o': ['below', 'edge', 'triangle', 'above', 'front']}]


def solve(o=['front', 'below', 'edge', 'triangle', 'above']):
    seen = {(0, 1, 0): 'front', (0, 0, 1): 'below', (1, 1, 0): 'edge', (0, 0, -1): 'above'}
    missing = set(o) - set(seen.values())
    assert len(missing) == 1
    return o.index(missing.pop()) + 1


def check(o=['front', 'below', 'edge', 'triangle', 'above']):
    # the outline is a triangle only if some view of the corners has three corners; count the corners of the outline for each view
    points = [(x, y, z) for x in (0, 2) for y in (0, 2) for z in (0, 2)] + [(1, 1, 4)]


    def outline(d):
        a, b, c = d
        flat = {(b * x - a * y, (a * a + b * b) * z - c * (a * x + b * y)) if a or b else (x, y) for x, y, z in points}
        ring = set()
        for p in flat:
            for r in flat - {p}:
                side = [(r[0] - p[0]) * (t[1] - p[1]) - (r[1] - p[1]) * (t[0] - p[0]) for t in flat - {p, r}]
                if min(side) >= 0 or max(side) <= 0:
                    far = [t for t, s in zip(flat - {p, r}, side) if s == 0 and (t[0] - p[0]) * (t[0] - r[0]) + (t[1] - p[1]) * (t[1] - r[1]) > 0]
                    if not far:
                        ring |= {p, r}
        return len(ring)


    fewest = min(outline(d) for d in product(range(-3, 4), repeat=3) if any(d))
    corners = {'front': 5, 'below': 4, 'edge': 5, 'triangle': 3, 'above': 4}
    return next(k for k, x in enumerate(o, 1) if corners[x] < fewest)

