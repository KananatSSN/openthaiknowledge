"""ข้อ 10 — 1/a + 1/b + 1/c = (ab + bc + ca)/abc = −18/−2 = 9, and log₂₇ 9 = ⅔.

``p`` is the −18. ``check`` finds the three roots for one value of k."""
import math
from fractions import Fraction

PARAMS = {'p': -18}
ANSWER = Fraction(2, 3)
VARIANTS = [{'p': -6}, {'p': -54}, {'p': -2}]


def solve(p):
    return math.log(-p / 2, 27)


def check(p):
    k = 1.5
    z = [complex(0.4, 0.9) ** n * 5 for n in range(3)]
    for _ in range(500):
        for i in range(3):
            x = z[i]
            d = (x - z[i - 1]) * (x - z[i - 2])
            z[i] = x - (((x + k) * x + p) * x + 2) / d
    return math.log(sum(1 / x for x in z).real, 27)
