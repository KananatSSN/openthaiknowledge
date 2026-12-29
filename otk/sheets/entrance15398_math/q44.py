"""ข้อ 44 — Only 1, 2, …, 10 and 10, 9, …, 1.

``check`` builds the rows in which each pair of neighbouring numbers touches."""
from math import factorial

PARAMS = {'n': 10}
ANSWER = 2 / factorial(10)
VARIANTS = [{'n': 6}]


def solve(n=10):
    return 2 / factorial(n)


def check(n=10):
    rows = [(k,) for k in range(1, n + 1)]
    for _ in range(n - 1):                      # n − 1 pairs need all n − 1 places, so every step is ±1
        rows = [r + (k,) for r in rows for k in (r[-1] - 1, r[-1] + 1) if 1 <= k <= n and k not in r]
    total = 1
    for k in range(1, n + 1):
        total *= k
    return len(rows) / total
