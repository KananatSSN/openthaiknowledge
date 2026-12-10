"""ข้อ 28 — log_{1/3} aₙ steps by 1/2, so aₙ₊₁/aₙ = (1/3)^(1/2) = 1/√3 and Σaₙ = 2/(1 − 1/√3) = 3 + √3.

The answer is the sum. ``check`` builds each term from its logarithm and adds them up."""

import math
from fractions import Fraction

PARAMS = {'a1': 2, 'base': Fraction(1, 3), 'd': Fraction(1, 2)}
ANSWER = 3 + math.sqrt(3)
VARIANTS = [{'a1': 5}, {'d': 1}, {'base': Fraction(1, 4), 'd': Fraction(1, 3)}]


def solve(a1=2, base=Fraction(1, 3), d=Fraction(1, 2)):
    r = float(base) ** float(d)
    return a1 / (1 - r)


def check(a1=2, base=Fraction(1, 3), d=Fraction(1, 2)):
    log0 = math.log(a1) / math.log(base)
    return sum(float(base) ** (log0 + n * float(d)) for n in range(4000))
