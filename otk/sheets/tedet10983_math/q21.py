"""ข้อ 21 — 52 · 53 and 76 · 77.

``check`` tries the pages; n is the second product."""
from math import isqrt

PARAMS = {'n': 5852}
ANSWER = 48
VARIANTS = [{'n': 6162}]


def solve(n=5852):
    f = lambda p: 2 * isqrt(p) + 1
    return f(n) - f(2756)


def check(n=5852):
    page = {k * (k + 1): 2 * k + 1 for k in range(1, 500)}
    return page[n] - page[2756]

