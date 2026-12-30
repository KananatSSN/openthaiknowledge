"""ข้อ 21 — f(3I), f(3T), f(3M), f(3C) are 8, 4, 6, 2, so statements 2 and 4 are right.

The answer is the option letter; ``check`` searches the numbers up to 8; k is the 3."""
from itertools import product

PARAMS = {'k': 3}
ANSWER = 'D'
VARIANTS = [{'k': 5}]


def solve(k=3):
    a, b, c, d = ((6, 8, 4, 2)[k * r % 4] for r in (3, 2, 0, 1))
    good = tuple(n for n, ok in enumerate((a < b, b < c, c < d, d < a), 1) if ok)
    return {(1, 3): 'A', (1, 4): 'B', (2, 3): 'C', (2, 4): 'D'}.get(good, 'E')


def check(k=3):
    f = [pow(8, n, 10) for n in range(100)]
    good = {1, 2, 3, 4}
    for i, t, m, c in product(range(1, 9), repeat=4):
        if f[i] < f[t] < f[m] < f[c]:
            v = [f[k * n] for n in (i, t, m, c)]
            good -= {n + 1 for n in range(4) if not v[n] < v[(n + 1) % 4]}
    return {(1, 3): 'A', (1, 4): 'B', (2, 3): 'C', (2, 4): 'D'}.get(tuple(sorted(good)), 'E')

