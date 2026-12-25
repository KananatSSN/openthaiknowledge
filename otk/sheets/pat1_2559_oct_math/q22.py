"""ข้อ 22 — the legs meet at a right angle and BC = 5 is the hypotenuse; the first line has slope 3/4, so the area is
½ · 25 · (3/5)(4/5) = 6.

The lines are px − qy − r = 0 and x + ay + s = 0. ``check`` finds a, the three points and the area by coordinates."""
from fractions import Fraction

PARAMS = {'p': 3, 'q': 4, 'r': 6, 's': 3}
ANSWER = 6
VARIANTS = [{'r': 21}, {'p': 1, 'q': 2, 's': 4}, {'p': 5, 'q': 12, 'r': 10, 's': 11}]


def solve(p, q, r, s):
    base = Fraction(r, p) + s
    return base * base * Fraction(p * q, 2 * (p * p + q * q))


def check(p, q, r, s):
    a = Fraction(p, q)                                   # p·1 + (−q)·a = 0
    den = p * a + q                                      # intersection by Cramer's rule
    x, y = Fraction(r * a - q * s) / den, Fraction(-p * s - r) / den
    assert p * x - q * y == r and x + a * y == -s
    B, C = Fraction(r, p), -s
    return abs((B - x) * (0 - y) - (C - x) * (0 - y)) / 2
