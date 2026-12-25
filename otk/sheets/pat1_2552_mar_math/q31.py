"""ข้อ 31 — a₁ = 4(1 − r), so a₂ = 4r(1 − r), largest at r = ½: 1.

4 is ``s``. ``check`` tries ratios in hundredths."""
from fractions import Fraction

PARAMS = {'s': 4}
ANSWER = 1
VARIANTS = [{'s': 12}, {'s': 1}, {'s': 10}]


def solve(s):
    return Fraction(s, 4)


def check(s):
    return max(s * (1 - r) * r for r in (Fraction(k, 100) for k in range(-99, 100)))
