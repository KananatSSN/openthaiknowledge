"""ข้อ 4 — Cost 20 parts, profit 7 parts: 35 %.

``check`` computes the money for all shirts; s is the 27."""
from fractions import Fraction

PARAMS = {'s': 27}
ANSWER = 35
VARIANTS = [{'s': 23}]


def solve(s=27):
    return (s - 20) * 5


def check(s=27):
    cost = 100 * 50
    sale = Fraction(cost * s, 20)
    return (sale - cost) / cost * 100

