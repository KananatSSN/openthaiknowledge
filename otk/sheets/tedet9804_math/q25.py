"""ข้อ 25 — A has 20% too much and B 10% too little.

``check`` tries the weights; a is the 40 g."""
from fractions import Fraction

PARAMS = {'a': 40}
ANSWER = 80
VARIANTS = [{'a': 30}]


def solve(a=40):
    return Fraction(a * (90 - 70), 70 - 60)


def check(a=40):
    return next(b for b in range(1, 10000) if 90 * a + 60 * b == 70 * (a + b))

