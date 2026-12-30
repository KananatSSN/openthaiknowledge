"""ข้อ 17 — 3 · 3 · 2 · 1.

``check`` lays out the cards; d lists the cards."""
from math import perm

PARAMS = {'d': (0, 1, 3, 5)}
ANSWER = 18
VARIANTS = [{'d': (0, 1, 3, 5, 7)}]


def solve(d=(0, 1, 3, 5)):
    n = len(d)
    return (n - 1) * perm(n - 1, 3)


def check(d=(0, 1, 3, 5)):
    return sum(len({*p}) == 4 for p in ((n // 1000, n // 100 % 10, n // 10 % 10, n % 10) for n in range(1000, 10000)) if set(p) <= set(d))

