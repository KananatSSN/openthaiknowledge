"""ข้อ 12 — 1.0 is 100% (option 4).

The answer is the decimal d as a percentage, d × 100. ``check`` searches whole and tenth percents."""

from fractions import Fraction

PARAMS = {'d': 1.0}
ANSWER = 100
VARIANTS = [{'d': 0.35}, {'d': 2.5}, {'d': 0.07}]


def solve(d=1.0):
    v = Fraction(str(d)) * 100
    return int(v) if v.denominator == 1 else float(v)


def check(d=1.0):
    for k in range(0, 100001):
        if abs(k / 1000 - d) < 1e-12:
            return k // 10 if k % 10 == 0 else k / 10
    return None
