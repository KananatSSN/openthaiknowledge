"""ข้อ 30 — k operations with the amounts d₁, …, d_k empty at most the 2^k − 1 different sums, and 1, 2, 4, …, 128 reach all of them: 255.

``check`` finds the largest N for small numbers of operations by search and continues the rule N → 2N + 1; k is the 8."""
from itertools import combinations_with_replacement

PARAMS = {'k': 8}
ANSWER = 255
VARIANTS = [{'k': 6}]


def solve(k=8):
    return 2 ** k - 1


def check(k=8):
    best = []
    for m in (1, 2, 3):
        top = 0
        for amounts in combinations_with_replacement(range(1, 10), m):
            sums = {0}
            for d in amounts:
                sums |= {s + d for s in sums}
            top = max(top, next(n for n in range(1, 100) if n not in sums) - 1)
        best.append(top)
    assert best[1] == 2 * best[0] + 1 and best[2] == 2 * best[1] + 1
    n = best[2]
    for _ in range(k - 3):
        n = 2 * n + 1
    return n
