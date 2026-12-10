"""ข้อ 40 — a prism on a regular octagon: each base holds C(4, 2) = 6 rectangles (pairs of diameters), every chord with its copy below
gives C(8, 2) = 28 upright rectangles, and each inscribed rectangle's pair of opposite sides, one on each base, gives 4 more per
rectangle (24): 12 + 28 + 24 = 64.

The answer is the count. ``n`` is the polygon's (even) number of sides. ``solve`` uses the count 6·C(n/2, 2) + C(n, 2); ``check`` tests
every four vertices."""

PARAMS = {'n': 8}
ANSWER = 64
VARIANTS = [{'n': 4}, {'n': 6}, {'n': 10}]


def solve(n=8):
    from math import comb
    return 6 * comb(n // 2, 2) + comb(n, 2)


def check(n=8):
    import math
    from itertools import combinations
    h = 1.37
    pts = [(math.cos(2 * math.pi * k / n), math.sin(2 * math.pi * k / n), z) for z in (0.0, h) for k in range(n)]
    d2 = lambda p, q: sum((a - b) ** 2 for a, b in zip(p, q))
    count = 0
    for quad in combinations(pts, 4):
        a, b, c, d = quad
        for p, q, r, s in ((a, b, c, d), (a, c, b, d), (a, d, b, c)):
            mid1 = [(x + y) / 2 for x, y in zip(p, q)]
            mid2 = [(x + y) / 2 for x, y in zip(r, s)]
            if all(abs(x - y) < 1e-9 for x, y in zip(mid1, mid2)) and abs(d2(p, q) - d2(r, s)) < 1e-9:
                count += 1
                break
    return count
