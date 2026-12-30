"""ข้อ 1 — −10 ◎ (−1/4) = (−39/4) ÷ (−1/4).

``check`` uses A/B − 1; a is the 6.75."""
from fractions import Fraction

PARAMS = {'a': 6.75}
ANSWER = 39
VARIANTS = [{'a': 3.75}]


def solve(a=6.75):
    op = lambda x, y: (x - y) / y
    return op(op(Fraction(a), Fraction(-3, 4)), Fraction(-1, 4))


def check(a=6.75):
    return (a / -0.75 - 1) / -0.25 - 1

