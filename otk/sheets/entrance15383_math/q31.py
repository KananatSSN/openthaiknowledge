"""ข้อ 31 — someone gets 3: 3 · 7!/(3! 2! 2!).

``check`` hands the things out in all 3⁷ ways."""
from itertools import product
from math import comb

PARAMS = {'n': 7}
ANSWER = 630
VARIANTS = [{'n': 6}, {'n': 8}]


def solve(n=7):
    return sum(comb(n, a) * comb(n - a, b) for a in range(2, n) for b in range(2, n) if n - a - b >= 2)


def check(n=7):
    return sum(min(f.count(p) for p in 'abc') >= 2 for f in product('abc', repeat=n))
