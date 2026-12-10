"""ข้อ 14 — 0.5 is 50% (option 1).

The answer is the decimal d as a percentage, d × 100. ``check`` searches whole and tenth percents."""

from fractions import Fraction

PARAMS = {'d': 0.5}
ANSWER = 50
VARIANTS = [{'d': 0.05}, {'d': 0.65}, {'d': 1.2}]


def solve(d=0.5):
    v = Fraction(str(d)) * 100
    return int(v) if v.denominator == 1 else float(v)


def check(d=0.5):
    for k in range(0, 100001):
        if abs(k / 1000 - d) < 1e-12:
            return k // 10 if k % 10 == 0 else k / 10
    return None
