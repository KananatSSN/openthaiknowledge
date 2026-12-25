"""ข้อ 35 — 3⁴ − 3·2⁴ + 3 = 36.

``m`` and ``n`` are the sizes 4 and 3. ``check`` lists the functions."""
from itertools import product
from math import comb

PARAMS = {'m': 4, 'n': 3}
ANSWER = 36
VARIANTS = [{'n': 2}, {'m': 5}, {'m': 3, 'n': 4}]


def solve(m, n):
    return sum((-1) ** k * comb(n, k) * (n - k) ** m for k in range(n + 1))


def check(m, n):
    return sum(len(set(f)) == n for f in product(range(n), repeat=m))
