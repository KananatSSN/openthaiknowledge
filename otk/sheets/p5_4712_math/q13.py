"""ข้อ 13 — 0.08 is ร้อยละ 8 (option 3).

The answer is the decimal d as a percentage, d × 100. ``check`` searches whole and tenth percents."""

from fractions import Fraction

PARAMS = {'d': 0.08}
ANSWER = 8
VARIANTS = [{'d': 0.8}, {'d': 0.125}, {'d': 1.5}]


def solve(d=0.08):
    v = Fraction(str(d)) * 100
    return int(v) if v.denominator == 1 else float(v)


def check(d=0.08):
    for k in range(0, 100001):
        if abs(k / 1000 - d) < 1e-12:
            return k // 10 if k % 10 == 0 else k / 10
    return None
