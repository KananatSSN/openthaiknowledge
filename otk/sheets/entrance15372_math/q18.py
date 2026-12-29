"""ข้อ 18 — (x² − 1)(2 + x) = 0 for x = −2, −1 and 1.

``check`` lists the 25 matrices."""
from fractions import Fraction as F

PARAMS = {'m': 2}
ANSWER = 0.6
VARIANTS = [{'m': 1}, {'m': 3}]


def solve(m=2):
    return F(2 + (m >= 2), 2 * m + 1)


def check(m=2):
    S = range(-m, m + 1)
    return F(sum((x * x - 1) * (2 + x) - y * 0 == 0 for x in S for y in S), len(S) ** 2)
