"""ข้อ 15 — (x − y)² + (y − z)² = 0, so x = y = z and the value is always 6/5.

``check`` searches a net of whole numbers for solutions; m is the 3 of 3z."""
from fractions import Fraction

PARAMS = {'m': 3}
ANSWER = 6 / 5
VARIANTS = [{'m': 4}]


def solve(m=3):
    return 2 * m / (2 + m)


def check(m=3):
    R = range(1, 16)
    values = {Fraction(2 * x * m * z, 2 * x * x + m * z * z) for x in R for y in R for z in R
              if x * x + 2 * y * y + z * z == 2 * y * (x + z)}
    return float(min(values))
