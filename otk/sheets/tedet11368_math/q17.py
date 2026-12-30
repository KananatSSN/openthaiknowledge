"""ข้อ 17 — The head is 2 triangles and 2 narrow rhombi, the body 11 triangles, the tail 2.

``check`` finds the area from coordinates; p lists the directions of the sides of head, body and tail."""
from fractions import Fraction
from itertools import combinations
from math import cos, isclose, radians, sin, sqrt

PARAMS = {'p': [(0, 30, 150, 120, 240, 270), (240, 300, 240, 0, 0, 60, 120, 120, 180), (30, 90, 210, 270)]}
ANSWER = 17
VARIANTS = [{'p': [(0, 30, 150, 120, 240, 270), (240, 300, 240, 0, 0, 60, 120, 120, 180)]}]


def solve(p=[(0, 30, 150, 120, 240, 270), (240, 300, 240, 0, 0, 60, 120, 120, 180), (30, 90, 210, 270)]):
    # area = a·√3/4 + b/2: a is the number of triangles, b of narrow rhombi; all other pieces are larger
    pieces = 0
    for t in p:
        a = b = 0
        for i, j in combinations(t, 2):
            s = (j - i) % 360
            sign, s = (1, s) if s <= 180 else (-1, 360 - s)
            # half the sine of s
            a += sign * (s in (60, 120))
            b += sign * {30: Fraction(1, 2), 150: Fraction(1, 2), 90: 1}.get(s, 0)
        pieces += a + b
    return pieces


def check(p=[(0, 30, 150, 120, 240, 270), (240, 300, 240, 0, 0, 60, 120, 120, 180), (30, 90, 210, 270)]):
    count = 0
    for t in p:
        x = y = area = 0.0
        for d in t:
            u, v = x + cos(radians(d)), y + sin(radians(d))
            area += (x * v - u * y) / 2
            x, y = u, v
        assert max(x, -x, y, -y) < 1e-9
        fits = [a + b for a in range(30) for b in range(6) if isclose(a * sqrt(3) / 4 + b / 2, area, abs_tol=1e-9)]
        count += fits[0]
    return count

