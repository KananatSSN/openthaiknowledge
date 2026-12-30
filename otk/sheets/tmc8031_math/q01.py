"""ข้อ 1 — (2x + 1)/(x² − 9) = 0 gives x = −1/2.

``check`` tests a net of eighths; c is the 1 above x² − 9."""
from fractions import Fraction

PARAMS = {'c': 1}
ANSWER = -1 / 2
VARIANTS = [{'c': 5}]


def solve(c=1):
    return -c / 2


def check(c=1):
    xs = [Fraction(k, 8) for k in range(-400, 401) if abs(k) != 24]
    return float(sum(x for x in xs if 1 / (x - 3) + 1 / (x + 3) + c / (x * x - 9) == 0))
