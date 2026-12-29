"""ข้อ 14 — sin(nπ − π/2) = (−1)^(n + 1), so the bracket is 2/5 and the sum is (2/5)/(3/5) = 2/3.

``check`` adds terms."""
from fractions import Fraction as F
from math import pi, sin

PARAMS = {'d': 5}
ANSWER = F(2, 3)
VARIANTS = [{'d': 4}]


def solve(d=5):
    return F(2, d - 2)


def check(d=5):
    return sum(((sin(n * pi - pi / 2) + (-1) ** (n + 1)) / ((-1) ** (n + 3) * d)) ** n for n in range(1, 120))
