"""ข้อ 22 — 95 teachers of 900 take 95 × 360/900 = 38°.

The answer is the angle. ``check`` uses floats."""

from fractions import Fraction

PARAMS = {'n': 900, 't': 95}
ANSWER = 38
VARIANTS = [{'t': 100}, {'n': 1800, 't': 95}, {'t': 50}]


def solve(n=900, t=95):
    v = Fraction(t * 360, n)
    return int(v) if v.denominator == 1 else float(v)


def check(n=900, t=95):
    v = t / n * 360
    return int(round(v)) if abs(v - round(v)) < 1e-9 else v
