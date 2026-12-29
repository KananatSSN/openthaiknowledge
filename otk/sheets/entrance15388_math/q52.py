"""ข้อ 52 — 1 − (0.5 + 0.2 − 0.1).

``check`` fills the four regions in tenths."""
from fractions import Fraction as F

PARAMS = {'both': F(1, 10)}
ANSWER = 0.4
VARIANTS = [{'both': F(1, 5)}, {'both': F(0)}]


def solve(both=F(1, 10)):
    return 1 - (F(1, 2) + F(1, 5) - both)


def check(both=F(1, 10)):
    b = both * 10
    return next(F(n, 10) for n in range(11) if (5 - b) + b + (2 - b) + n == 10)
