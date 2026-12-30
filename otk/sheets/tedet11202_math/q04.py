"""ข้อ 4 — 1.5% of 5,600.

``check`` takes the discount item by item; v is the price of the vacuum cleaner."""
from fractions import Fraction

PARAMS = {'v': 3100}
ANSWER = 84
VARIANTS = [{'v': 3500}]


def solve(v=3100):
    return Fraction(15, 1000) * (2500 + v)


def check(v=3100):
    return 2500 / 100 * 1.5 + v / 100 * 1.5

