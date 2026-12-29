"""ข้อ 28 — 1 − (2/3 + 4/9 − 1/4).

``check`` counts the four regions in 36ths."""
from fractions import Fraction as F

PARAMS = {'both': F(1, 4)}
ANSWER = F(5, 36)
VARIANTS = [{'both': F(1, 3)}, {'both': F(1, 6)}]


def solve(both=F(1, 4)):
    return 1 - (F(2, 3) + F(4, 9) - both)


def check(both=F(1, 4)):
    b = both * 36
    return next(F(n, 36) for n in range(37) if (24 - b) + (16 - b) + b + n == 36)
