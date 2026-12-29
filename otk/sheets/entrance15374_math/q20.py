"""ข้อ 20 — x²/9 + y²/4 = 1 has the focus (−√5, 0); the circle has r² = 4 + 5 = 9.

``check`` completes the square from k and m and tests a point of the circle."""
from math import sqrt

PARAMS = {'a2': 9, 'b2': 4, 'c': 4}
ANSWER = 3
VARIANTS = [{'c': 11}, {'a2': 25, 'b2': 9, 'c': 9}]


def solve(a2=9, b2=4, c=4):
    return sqrt(c + a2 - b2)


def check(a2=9, b2=4, c=4):
    a, b = sqrt(a2), sqrt(b2)
    lo, hi = 0.0, a                     # the focus is at distance a from the end of the minor axis
    for _ in range(100):
        s = (lo + hi) / 2
        lo, hi = (s, hi) if s * s + b * b < a * a else (lo, s)
    k = 2 * lo                          # centre (−k/2, 0)
    y = sqrt(c + k * k / 4)             # the point above the centre
    assert abs(k * k / 4 - k * k / 2 + y * y - c) < 1e-9
    return y
