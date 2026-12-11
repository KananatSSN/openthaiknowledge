"""ข้อ 25 — all colourings 4⁵ minus those without blue 3⁵: 1024 − 243 = 781.

The answer is how many colourings of n shapes with k colours use one given colour. ``check`` lists them."""

from itertools import product

PARAMS = {'n': 5, 'k': 4}
ANSWER = 781
VARIANTS = [{'n': 3}, {'k': 2}, {'n': 4, 'k': 6}]


def solve(n=5, k=4):
    return k ** n - (k - 1) ** n


def check(n=5, k=4):
    return sum(1 for c in product(range(k), repeat=n) if 0 in c)
