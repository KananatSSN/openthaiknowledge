"""ข้อ 7 — ADC is 24 and ABC is 18/12 of it.

``check`` uses coordinates; t is the area of ADE."""
from fractions import Fraction

PARAMS = {'t': 8}
ANSWER = 36
VARIANTS = [{'t': 10}]


def solve(t=8):
    return t * 6 // 2 * 18 // 12


def check(t=8):
    # A at height h over BC: ADC = 6h, EDC = 4h, so ADE = 2h
    h = Fraction(t, 2)
    return 18 * h / 2

