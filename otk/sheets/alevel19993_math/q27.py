"""ข้อ 27 — โน้ต's total is even when the number of 5-baht coins is even: half of all 2¹⁰ results, 0.5.

All 10 tosses are read as giving โน้ต one coin (5 baht for heads); counting only 5 tosses also gives 1/2.
``heads`` is the chance of heads in twelfths. ``check`` lists the results."""
from fractions import Fraction
from itertools import product

PARAMS = {'tosses': 10, 'heads': 6}
ANSWER = 0.5
VARIANTS = [{'heads': 4}, {'tosses': 5, 'heads': 3}, {'tosses': 6, 'heads': 8}]


def solve(tosses=10, heads=6):
    return (1 + (1 - 2 * Fraction(heads, 12)) ** tosses) / 2


def check(tosses=10, heads=6):
    p, total = Fraction(heads, 12), 0
    for coins in product((5, 2), repeat=tosses):
        if sum(coins) % 2 == 0:
            total += p ** coins.count(5) * (1 - p) ** coins.count(2)
    return total
