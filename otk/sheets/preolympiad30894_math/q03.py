"""ข้อ 3 — 60 baht is 40% of the cost, so the cost is 150 and the price 127.5 baht.

A loss of p% becomes a gain of q% with ``more`` baht. ``check`` tries costs in half baht."""
from fractions import Fraction

PARAMS = {'p': 15, 'q': 25, 'more': 60}
ANSWER = Fraction(255, 2)
VARIANTS = [{'p': 10, 'q': 20}, {'more': 80}, {'p': 5, 'q': 35, 'more': 100}]


def solve(p=15, q=25, more=60):
    cost = Fraction(100 * more, p + q)
    return cost * (100 - p) / 100


def check(p=15, q=25, more=60):
    for n in range(1, 5000):
        price = Fraction(n, 2) * (100 - p) / 100
        if price + more == Fraction(n, 2) * (100 + q) / 100:
            return price
