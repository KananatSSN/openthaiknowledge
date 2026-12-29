"""ข้อ 25 — One pair of last two digits out of 100 wins, so the chance is 1/100.

``check`` lists every ending."""
from fractions import Fraction
from itertools import product

PARAMS = {'digits': 2}
ANSWER = Fraction(1, 100)
VARIANTS = [{'digits': 1}, {'digits': 3}, {'digits': 4}]


def solve(digits=2):
    return Fraction(1, 10 ** digits)


def check(digits=2):
    endings = list(product(range(10), repeat=digits))
    ticket = tuple(range(3, 3 + digits))
    return Fraction(sum(e == ticket for e in endings), len(endings))
