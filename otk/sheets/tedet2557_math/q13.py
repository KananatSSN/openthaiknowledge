"""ข้อ 13 — a + b = 95 in the ratio 8 : 11.

``check`` tries a and b; t is the 200 families."""
from fractions import Fraction

PARAMS = {'t': 200}
ANSWER = 240
VARIANTS = [{'t': 219}]


def solve(t=200):
    rest = t - 105
    a, b = Fraction(8 * rest, 19), Fraction(11 * rest, 19)
    return a - b - 100 * a / t + 10 * 100 * b / t


def check(t=200):
    for a in range(t):
        b = t - 15 - 23 - 41 - 18 - 8 - a
        if b > 0 and 11 * a == 8 * b:
            return a - b - Fraction(100 * a, t) + 1000 * Fraction(b, t)
    return None

