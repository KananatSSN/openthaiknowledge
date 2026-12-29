"""ข้อ 54 — f(n) = 2²ⁿ⁻¹, and (3/2)·(2/3)(4¹⁰ − 1) = 2²⁰ − 1.

``check`` adds the even binomial coefficients."""
from math import comb

PARAMS = {'n': 10}
ANSWER = 2 ** 20 - 1
VARIANTS = [{'n': 4}]


def solve(n=10):
    return 4 ** n - 1


def check(n=10):
    return 3 * sum(comb(2 * i, k) for i in range(1, n + 1) for k in range(0, 2 * i + 1, 2)) / 2
