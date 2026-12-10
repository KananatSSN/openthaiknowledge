"""ข้อ 2.7 — the group with denominator n adds to (n − 1)/2; for n = 2 to 49 that is (1 + 2 + … + 48)/2 = 588.

The answer is the sum. ``check`` adds every fraction exactly."""

from fractions import Fraction

PARAMS = {'top': 49}
ANSWER = 588
VARIANTS = [{'top': 20}, {'top': 100}, {'top': 7}]


def solve(top=49):
    v = Fraction((top - 1) * top, 4)
    return int(v) if v.denominator == 1 else float(v)


def check(top=49):
    v = sum(Fraction(k, n) for n in range(2, top + 1) for k in range(1, n))
    return int(v) if v.denominator == 1 else float(v)
