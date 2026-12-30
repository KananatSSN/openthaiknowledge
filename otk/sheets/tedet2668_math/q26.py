"""ข้อ 26 — 98, 76, 87, 96 and, from behind with both ends folded back, 69.

``check`` folds the strip in all ways and looks from both sides; d lists the digits."""
from itertools import product

PARAMS = {'d': (9, 8, 7, 6)}
ANSWER = 426
VARIANTS = [{'d': (9, 8, 7, 5)}]


def solve(d=(9, 8, 7, 6)):
    a, b, c, e = d
    return sum(10 * x + y for x, y in {(a, b), (b, c), (c, e), (a, e), (e, a)})


def check(d=(9, 8, 7, 6)):
    found = set()
    for folds in product((1, -1), repeat=3):
        way, left, cells = 1, 0, []
        for k in range(4):
            cells.append((left if way == 1 else left - 1, way, d[k]))
            left += way                       # the edge shared with the next part
            if k < 3:
                way *= folds[k]
        places = sorted({p for p, _, _ in cells})
        if len(places) == 2:
            for view in (1, -1):              # -1 looks from behind, there left and right change
                one, two = places[::view]
                for x in (v for p, w, v in cells if p == one and w == view):
                    for y in (v for p, w, v in cells if p == two and w == view):
                        found.add(10 * x + y)
    return sum(found)

