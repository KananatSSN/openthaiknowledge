"""ข้อ 21 — One corner next to G is D or A, the other H or I: 4 + 4 + 4 + 3.

``check`` tests every quadrilateral with the triangle; t lists the corners of the triangle in hundredths."""
from itertools import permutations

PARAMS = {'t': ((25, 77), (25, 25), (78, 25))}
ANSWER = 15
VARIANTS = [{'t': ((25, 177), (25, 125), (78, 125))}]


def solve(t=((25, 77), (25, 25), (78, 25))):
    def turn(a, b, c):
        return (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])
    n = 0
    for u in (100, 200):
        for v in (100, 200):
            for r in ((x, y) for x in (100, 200) for y in (100, 200)):
                ring = ((0, 0), (v, 0), r, (0, u))
                # all these are convex or bend inward at r only
                if turn((v, 0), r, (0, u)) != 0:
                    fan = [((0, 0), (v, 0), r), ((0, 0), r, (0, u))]
                    n += all(any(all(turn(f[i - 1], f[i], p) >= 0 for i in range(3)) for f in fan) for p in t) and (turn(*ring[1:]) > 0 or all(turn((v, 0), r, p) >= 0 and turn(r, (0, u), p) >= 0 for p in t))
    return n


def check(t=((25, 77), (25, 25), (78, 25))):
    pts = [(x, y) for x in (0, 100, 200) for y in (0, 100, 200)]
    def inside(ring, p):
        odd = False
        for i in range(4):
            (a, b), (c, d) = ring[i - 1], ring[i]
            if (b > p[1]) != (d > p[1]) and p[0] < a + (c - a) * (p[1] - b) / (d - b):
                odd = not odd
        return odd
    cx, cy = sum(x for x, y in t) / 3, sum(y for x, y in t) / 3
    test = [(x, y) for x, y in t] + [((t[i][0] + t[i - 1][0]) / 2, (t[i][1] + t[i - 1][1]) / 2) for i in range(3)] + [(cx, cy)]
    seen = set()
    for a, r, b in permutations(pts[1:], 3):
        if a[0] * b[0] + a[1] * b[1] == 0 and a[0] * b[1] > a[1] * b[0]:
            cross = (r[0] - a[0]) * (b[1] - a[1]) - (r[1] - a[1]) * (b[0] - a[0])
            on = [p for p in ((a, r), (r, b)) if p[0][0] * p[1][1] == p[0][1] * p[1][0]]
            if cross != 0 and not on and all(inside(((0, 0), a, r, b), p) for p in test):
                seen.add((a, r, b))
    return len(seen)

