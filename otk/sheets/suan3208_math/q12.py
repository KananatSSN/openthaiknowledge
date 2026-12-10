"""ข้อ 12 — the three sums total 2(x1 + x2 + x3) = 262, so x3 = 131 − 87 = 44 = 22 × 2.

The answer is x3 ÷ 2. ``check`` tries every x1."""

from fractions import Fraction

PARAMS = {'s12': 87, 's23': 111, 's13': 64}
ANSWER = 22
VARIANTS = [{'s23': 115, 's13': 68}, {'s12': 85, 's13': 62}, {'s12': 10, 's23': 20, 's13': 14}]


def solve(s12=87, s23=111, s13=64):
    v = Fraction(s23 + s13 - s12, 2) / 2
    return int(v) if v.denominator == 1 else float(v)


def check(s12=87, s23=111, s13=64):
    for x1 in range(1, s12):
        x2 = s12 - x1
        x3 = s13 - x1
        if x3 > 0 and x2 + x3 == s23:
            return x3 // 2 if x3 % 2 == 0 else x3 / 2
    return None
