"""ข้อ 26 — 0.9W + W + 5W/6 = 328.

``check`` tries the widths; s is the 328 cm."""
from fractions import Fraction

PARAMS = {'s': 328}
ANSWER = 120
VARIANTS = [{'s': 164}]


def solve(s=328):
    a, b, c = (Fraction(1, 2 * n) for n in (5, 4, 3))
    return s / (8 * a + (a + b) + 6 * b + (b + c) + 4 * c)


def check(s=328):
    for W in range(1, 1000):
        r = [Fraction(W, 10), Fraction(W, 8), Fraction(W, 6)]
        path = sum((n - 1) * 2 * x for n, x in zip((5, 4, 3), r)) + r[0] + r[1] + r[1] + r[2]
        if path == s:
            return W
    return None

