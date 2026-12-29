"""ข้อ 26 — f(x) + f(−x) = −10, so f(7) = −17 and |f(7)| = 17.

``check`` chooses a and b and works c out."""
from fractions import Fraction

PARAMS = {'k': -5}
ANSWER = 17
VARIANTS = [{'k': -4}]


def solve(k=-5):
    return abs(2 * k - 7)


def check(k=-5):
    values = set()
    for a, b in ((1, 2), (-3, 5), (0, 4)):
        c = Fraction(7 - k + a * 7 ** 7 + b * 7 ** 3, -7)
        values.add(abs(a * 7 ** 7 + b * 7 ** 3 + 7 * c + k))
    assert len(values) == 1
    return values.pop()
