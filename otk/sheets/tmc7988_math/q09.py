"""ข้อ 9 — The last digits of 8ⁿ are 8, 4, 2, 6, so f = 2, 4, 6, 8: 4 + 20 + 36 + 40 = 100.

``check`` searches the numbers up to 8; k is the coefficient of f(C)."""
from itertools import product

PARAMS = {'k': 5}
ANSWER = 100
VARIANTS = [{'k': 6}]


def solve(k=5):
    return 2 * 2 + 5 * 4 + 6 * 6 + k * 8


def check(k=5):
    f = [pow(8, n, 10) for n in range(9)]
    values = {2 * f[i] + 5 * f[t] + 6 * f[m] + k * f[c] for i, t, m, c in product(range(1, 9), repeat=4) if f[i] < f[t] < f[m] < f[c]}
    assert len(values) == 1
    return values.pop()

