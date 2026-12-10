"""ข้อ 8 — A = 0.8 × 0.8 × 1500 = 960 baht.

The answer is A's money. ``check`` steps from C."""

from fractions import Fraction

PARAMS = {'c': 1500, 'p1': 80, 'p2': 80}
ANSWER = 960
VARIANTS = [{'c': 2000}, {'p1': 60}, {'p2': 50}]


def solve(c=1500, p1=80, p2=80):
    v = Fraction(c * p1 * p2, 10000)
    return int(v) if v.denominator == 1 else float(v)


def check(c=1500, p1=80, p2=80):
    b = c * p2 / 100
    a = b * p1 / 100
    return int(round(a)) if abs(a - round(a)) < 1e-9 else a
