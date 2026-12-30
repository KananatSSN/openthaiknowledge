"""ข้อ 22 — |3x + 4| ≤ 5 gives −3 ≤ x ≤ 1/3 (−3 ≤ |3x + 4| always holds). The answer lists the ends.

``check`` tests a net of 24ths; top is the 5."""
from fractions import Fraction

PARAMS = {'top': 5}
ANSWER = (-3, 1 / 3)
VARIANTS = [{'top': 7}]


def solve(top=5):
    return ((-top - 4) / 3, (top - 4) / 3)


def check(top=5):
    good = [Fraction(k, 24) for k in range(-480, 481) if -3 <= abs(3 * Fraction(k, 24) + 4) <= top]
    assert len(good) == (good[-1] - good[0]) * 24 + 1
    return (float(good[0]), float(good[-1]))
