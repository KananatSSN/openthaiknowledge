"""ข้อ 5 — The legs are the heights 1.5 and 2, so the longest side is 2.5 (and 1.5 · 2/2.5 = 1.2).

``check`` takes the sides as 1/h and finds the scale from the area; h are the heights."""
from math import hypot, sqrt

PARAMS = {'h': (1.2, 1.5, 2)}
ANSWER = 2.5
TOL = 1e-6
VARIANTS = [{'h': (2.4, 3, 4)}]


def solve(h=(1.2, 1.5, 2)):
    a, b = sorted(h)[1:]
    assert abs(a * b / hypot(a, b) - min(h)) < 1e-9
    return hypot(a, b)


def check(h=(1.2, 1.5, 2)):
    a, b, c = (1 / v for v in h)
    s = (a + b + c) / 2
    # sides ka, kb, kc have the area k²·S and also k/2 (side times height over 2)
    k = 1 / (2 * sqrt(s * (s - a) * (s - b) * (s - c)))
    return k * max(a, b, c)

