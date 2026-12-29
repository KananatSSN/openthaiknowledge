"""ข้อ 45 — The top is −2 times the bottom, so the value is −2.

(6a² − t/4)/(t/8 − 3a²) with t = b² − c. ``check`` puts in several a and b."""
from fractions import Fraction

PARAMS = {'c': 7}
ANSWER = -2
VARIANTS = [{'c': 3}, {'c': -2}, {'c': 11}]


def solve(c=7):
    return Fraction(6, -3)                       # and (−1/4)/(1/8) is the same number


def check(c=7):
    values = set()
    for a, b in ((1, 2), (2, 5), (3, 1), (Fraction(1, 2), 6)):
        t = Fraction(b * b - c)
        if t / 8 != 3 * a * a:
            values.add((6 * a * a - t / 4) / (t / 8 - 3 * a * a))
    assert len(values) == 1
    return values.pop()
