"""ข้อ 19 — x/10 = 10/(x + 15) gives x = 5 and the ratio 2; the perimeters are 48 and 24: 12 + 8 = 20.

``check`` searches x; bc is the 18."""
from fractions import Fraction

PARAMS = {'bc': 18}
ANSWER = 20
TOL = 1e-09
VARIANTS = [{'bc': 24}]


def solve(bc=18):
    p = 10 + bc + 20
    return p / 4 + p / 2 / 3


def check(bc=18):
    x = next(k for k in range(1, 50) if k * (k + 15) == 10 * 10)
    k = Fraction(x, 10)
    return float(Fraction(10 + bc + x + 15, 4) + (x + 10 + k * bc) / 3)

