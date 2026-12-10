"""ข้อ 6 — 0.12 is 12% (option 3).

The answer is d × 100. ``check`` searches whole and tenth percents."""

from fractions import Fraction

PARAMS = {'d': 0.12}
ANSWER = 12
VARIANTS = [{'d': 0.5}, {'d': 0.075}, {'d': 1.35}]


def solve(d=0.12):
    v = Fraction(str(d)) * 100
    return int(v) if v.denominator == 1 else float(v)


def check(d=0.12):
    for k in range(0, 100001):
        if abs(k / 1000 - d) < 1e-12:
            return k // 10 if k % 10 == 0 else k / 10
    return None
