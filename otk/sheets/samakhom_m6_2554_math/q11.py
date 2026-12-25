"""ข้อ 11 — aₙ = n(n − 1)/2, so the sum is C(26, 3) = 2600.

``n`` is the 25. ``check`` adds the terms from the rule."""
from math import comb

PARAMS = {'n': 25}
ANSWER = 2600
VARIANTS = [{'n': 1}, {'n': 10}, {'n': 40}]


def solve(n):
    return comb(n + 1, 3)


def check(n):
    a, total = 0, 0
    for k in range(2, n + 1):
        a += k - 1
        total += a
    return total
