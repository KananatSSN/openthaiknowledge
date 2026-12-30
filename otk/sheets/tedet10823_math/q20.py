"""ข้อ 20 — 486 + 162 + 72 + 32 = 752.

``check`` builds the figure with coordinates and measures it; s is the 486."""
from cmath import rect
from math import pi

PARAMS = {'s': 486}
ANSWER = 752
VARIANTS = [{'s': 729}]


def solve(s=486):
    return s + s // 3 + s * 4 // 27 + s * 16 // 243


def check(s=486):
    p = [0j, 1 + 0j, rect(1, -pi / 3)][::-1]

    def area(p):
        return abs(sum((a.conjugate() * b).imag for a, b in zip(p, p[1:] + p[:1]))) / 2
    first = area(p)
    for _ in range(3):
        new = []
        for a, b in zip(p, p[1:] + p[:1]):
            d = (b - a) / 3
            new += [a, a + d, a + d + d * rect(1, -pi / 3), a + 2 * d]
        p = new
    return round(s * area(p) / first, 6)

