"""ข้อ 16 — The deposit covers 146.41/1.1 + 146.41/1.1² + 146.41/1.1³ + 146.41/1.1⁴ = 133.1 + 121 + 110 + 100 = 464.1, so 465 dollars.

``check`` runs the account for each whole deposit."""
from fractions import Fraction
from math import ceil

PARAMS = {'months': 4}
ANSWER = 465
VARIANTS = [{'months': 2}]


def solve(months=4):
    return ceil(sum(Fraction(14641, 100) * Fraction(10, 11) ** k for k in range(1, months + 1)))


def check(months=4):
    deposit = 0
    while True:
        deposit += 1
        cents = Fraction(deposit * 100)
        for _ in range(months):
            cents = cents * 11 / 10 - 14641
        if cents >= 0:
            return deposit
