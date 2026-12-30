"""ข้อ 20 — 3a is 30 % of the cost, so a is 10 % of it and a discount of 2a leaves a gain of 10 %.

``check`` finds the price from a cost of 100; k is the 2 in 2a."""
from fractions import Fraction

PARAMS = {'k': 2}
ANSWER = 10
VARIANTS = [{'k': 3}]


def solve(k=2):
    return 30 - 10 * k


def check(k=2):
    # price − 4a = 90 and price − a = 120
    a = Fraction(120 - 90, 4 - 1)
    price = 120 + a
    return float(price - k * a - 100)

