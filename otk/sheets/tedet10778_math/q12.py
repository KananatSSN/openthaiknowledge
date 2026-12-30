"""ข้อ 12 — The numbers repeat every four cells, so b = −3/2, c = 1/6 and a = d.

``check`` fills the cells one after another; u is the denominator 6."""
from fractions import Fraction

PARAMS = {'u': 6}
ANSWER = 8
VARIANTS = [{'u': 4}]


def solve(u=6):
    x = Fraction(3, 2) + Fraction(1, u)         # −(b − c)
    return x.numerator + x.denominator


def check(u=6):
    cell = [Fraction(-3, 2), Fraction(1, u), Fraction(7, 4)]
    while len(cell) < 8:
        cell.append(Fraction(-1, 2) - sum(cell[-3:]))
    assert cell[6] == Fraction(7, 4)
    a, b, c, d = cell[3], cell[4], cell[5], cell[7]
    x = -(a + b - c - d)
    return next(n + m for m in range(1, 100) for n in range(1, 1000) if n == x * m)

