"""ข้อ 4 — (x − 1)² > 4(x − 2)² gives (3x − 5)(x − 3) < 0, and x ≠ 2.

``check`` tests twelfths."""
from fractions import Fraction as F

PARAMS = {'k': 2}
ANSWER = '5/3, 3'                               # the ends of the solution, 2 left out
VARIANTS = [{'k': 3}, {'k': 4}]


def solve(k=2):
    return f'{F(2 * k + 1, k + 1)}, {F(2 * k - 1, k - 1)}'


def check(k=2):
    n = 12 * (k * k - 1)
    good = [i for i in range(-9 * n, 9 * n) if i != 2 * n and abs(F(i, n) - 1) > k * abs(F(i, n) - 2)]
    assert good == [i for i in range(good[0], good[-1] + 1) if i != 2 * n]
    return f'{F(good[0] - 1, n)}, {F(good[-1] + 1, n)}'
