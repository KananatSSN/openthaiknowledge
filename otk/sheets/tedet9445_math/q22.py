"""ข้อ 22 — 9 < x² < 41.

``check`` tests the triangles by their angles; s is the side 5."""
from math import isqrt

PARAMS = {'s': 5}
ANSWER = 44
VARIANTS = [{'s': 6}]


def solve(s=5):
    low, high = s * s - 16, s * s + 16
    return isqrt(low) + high


def check(s=5):
    def acute(x):
        t = sorted((16, s * s, x))               # the squares of the sides
        return t[0] + t[1] > t[2]
    xx = [i / 1000 for i in range(1, 100000) if acute(i / 1000)]
    low, high = xx[0], xx[-1]
    a = max(a for a in range(30) if a * a <= low)
    return a + min(b for b in range(200) if b >= high)

