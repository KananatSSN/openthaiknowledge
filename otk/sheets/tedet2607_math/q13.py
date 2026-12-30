"""ข้อ 13 — x = 17 − 12√2 is a root of x² − 34x + 1, so the value is 99.

``check`` computes with high precision; c is the 100."""
from decimal import Decimal

PARAMS = {'c': 100}
ANSWER = 99
VARIANTS = [{'c': 70}]


def solve(c=100):
    return c - 1


def check(c=100):
    r = Decimal(2).sqrt()
    x = (3 - 2 * r) / (3 + 2 * r)
    return round(float(x * x - 34 * x + c), 9)

