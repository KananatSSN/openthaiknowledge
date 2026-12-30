"""ข้อ 10 — The largest coefficient takes the smallest number: 6 · 1 + 5 · 2 + 5 · 3 + 2 · 4 = 39.

``check`` tries different numbers up to 8; w are the coefficients."""
from itertools import permutations

PARAMS = {'w': (2, 5, 6, 5)}
ANSWER = 39
VARIANTS = [{'w': (2, 3, 7, 1)}]


def solve(w=(2, 5, 6, 5)):
    return sum(k * v for k, v in enumerate(sorted(w, reverse=True), 1))


def check(w=(2, 5, 6, 5)):
    return min(sum(a * b for a, b in zip(w, p)) for p in permutations(range(1, 9), 4))

