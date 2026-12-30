"""ข้อ 13 — Each digit stands 12 times in each place: 12 · 25 · 111.

``check`` adds all numbers; d lists the cards."""
from itertools import permutations

PARAMS = {'d': (1, 3, 5, 7, 9)}
ANSWER = 150
VARIANTS = [{'d': (1, 2, 5, 7, 9)}]


def solve(d=(1, 3, 5, 7, 9)):
    return sum(d) * 12 * 111 // 222


def check(d=(1, 3, 5, 7, 9)):
    return sum(100 * a + 10 * b + c for a, b, c in permutations(d, 3)) / 222

