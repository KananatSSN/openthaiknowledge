"""ข้อ 29 — b/(2a) = 1, so b = 2a, the ratio is 2a²/(5a²) = 2/5 and the sum (2/5)/(3/5) = ⅔.

The limit is ``g``. ``check`` adds the series for a = 3."""
from fractions import Fraction

PARAMS = {'g': 1}
ANSWER = Fraction(2, 3)
VARIANTS = [{'g': 2}, {'g': Fraction(1, 2)}, {'g': -1}]


def solve(g):
    r = Fraction(2 * g) / (1 + 4 * g * g)
    return r / (1 - r)


def check(g):
    a = 3
    b = float(2 * a * g)
    return sum((a * b / (a * a + b * b)) ** n for n in range(1, 200))
