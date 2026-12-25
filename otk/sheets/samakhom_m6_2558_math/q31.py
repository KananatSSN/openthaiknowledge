"""ข้อ 31 — the 3 × 3 corner is free and settles the rest: 2⁹/2¹⁶ = 1/128.

``n`` is the 4. ``check`` tries all tables."""
from fractions import Fraction
from itertools import product

PARAMS = {'n': 4}
ANSWER = Fraction(1, 128)
VARIANTS = [{'n': 1}, {'n': 2}, {'n': 3}]


def solve(n):
    return Fraction(2 ** ((n - 1) ** 2), 2 ** (n * n))


def check(n):
    good = 0
    for rows in product(range(2 ** n), repeat=n):
        both = 0
        for r in rows:
            both ^= r
        good += both == 0 and all(r.bit_count() % 2 == 0 for r in rows)
    return Fraction(good, 2 ** (n * n))
