"""ข้อ 21 — 144 engineers of 900 is 16%.

The answer is the percentage. ``check`` uses floats."""

from fractions import Fraction

PARAMS = {'n': 900, 'eng': 144}
ANSWER = 16
VARIANTS = [{'eng': 180}, {'n': 1200}, {'eng': 90}]


def solve(n=900, eng=144):
    v = Fraction(100 * eng, n)
    return int(v) if v.denominator == 1 else float(v)


def check(n=900, eng=144):
    v = eng / n * 100
    return int(round(v)) if abs(v - round(v)) < 1e-9 else v
