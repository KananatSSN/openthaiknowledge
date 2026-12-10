"""ข้อ 4 — a 6 × 6 × 6 cube has 6 × 4² = 96 small cubes with one painted face out of 216: 4/9.

The answer is the probability. ``check`` paints every small cube."""

from fractions import Fraction

PARAMS = {'n': 6}
ANSWER = 4 / 9
VARIANTS = [{'n': 4}, {'n': 5}, {'n': 10}]
TOL = 1e-12


def solve(n=6):
    return float(Fraction(6 * (n - 2) ** 2, n ** 3))


def check(n=6):
    from itertools import product
    one = sum(1 for c in product(range(n), repeat=3) if sum((x == 0) + (x == n - 1) for x in c) == 1)
    return one / n ** 3
