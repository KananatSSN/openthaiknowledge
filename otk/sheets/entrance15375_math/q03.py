"""ข้อ 3 — f(x) = x³ + 8√x − 5x + C with C = −8, so f(4) = 64 + 16 − 20 − 8.

``check`` adds f′ over short steps from 1."""
from math import sqrt

PARAMS = {'start': -4, 'at': 4}
ANSWER = 52
VARIANTS = [{'at': 9}, {'start': 10}]


def solve(start=-4, at=4):
    return start + (at ** 3 + 8 * sqrt(at) - 5 * at) - 4


def check(start=-4, at=4):
    n = 4000
    h = (at - 1) / n
    return start + h / 3 * sum((1 if i in (0, n) else 4 if i % 2 else 2)
                               * (3 * (1 + i * h) ** 2 + 4 / sqrt(1 + i * h) - 5) for i in range(n + 1))
