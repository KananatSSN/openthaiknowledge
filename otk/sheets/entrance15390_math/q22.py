"""ข้อ 22 — the terms are 1, 2, …, n, so n(n + 1)/2 = n² − 21 and n = 7: 2⁸ − 1.

``check`` adds the logarithms for each n."""
from math import log

PARAMS = {'k': 21}
ANSWER = 255
VARIANTS = [{'k': 15}, {'k': 28}]


def solve(k=21):
    n = next(n for n in range(1, 100) if n * (n - 1) == 2 * k)
    return 2 ** (n + 1) - 1


def check(k=21):
    for n in range(1, 50):
        if abs(sum(log(2) / log(2 ** (1 / r)) for r in range(1, n + 1)) - n * n + k) < 1e-6:
            return sum(2 ** i for i in range(n + 1))
