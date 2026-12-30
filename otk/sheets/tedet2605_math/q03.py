"""ข้อ 3 — y = 2.5x + 5 cuts the axes at −2 and 5.

``check`` uses proportions between the points; h is the 10."""
from fractions import Fraction

PARAMS = {'h': 10}
ANSWER = 3
VARIANTS = [{'h': 7}]


def solve(h=10):
    m = Fraction(h + 5, 6)
    b = h - 2 * m
    return b - b / m


def check(h=10):
    a = -4 + Fraction(6 * 5, h + 5)
    b = -5 + Fraction(4 * (h + 5), 6)
    return a + b

