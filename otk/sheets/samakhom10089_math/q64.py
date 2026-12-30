"""ข้อ 64 — h(x) = 2(x/4) = x/2, so h²⁰(x) = x/2²⁰.

``check`` applies h repeatedly to a number; n is the number of times."""
from math import isclose, sqrt

PARAMS = {'n': 20}
ANSWER = 'x/2^20'
VARIANTS = [{'n': 12}]


def solve(n=20):
    return f'x/2^{n}'


def check(n=20):
    start = value = 7.0
    for _ in range(n):
        value = 2 * sqrt(value / 4) ** 2
    power = next(k for k in range(100) if isclose(value * 2 ** k, start, rel_tol=1e-9))
    return f'x/2^{power}'
