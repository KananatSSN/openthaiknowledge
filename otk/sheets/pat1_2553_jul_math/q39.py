"""ข้อ 39 — 1/aₙ = ¼(√(n² + (n + 1)²) − √(n² + (n − 1)²)), which telescopes to ¼(√(20² + 21²) − 1) = (29 − 1)/4 = 7.

20 is ``n``. ``check`` adds the terms."""
import math

PARAMS = {'n': 20}
ANSWER = 7
VARIANTS = [{'n': 3}, {'n': 119}, {'n': 8}]


def solve(n):
    return (math.sqrt(n * n + (n + 1) ** 2) - 1) / 4


def check(n):
    return math.fsum(1 / (math.sqrt(1 + (1 + 1 / k) ** 2) + math.sqrt(1 + (1 - 1 / k) ** 2)) for k in range(1, n + 1))
