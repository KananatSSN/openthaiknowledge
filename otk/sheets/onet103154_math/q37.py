"""ข้อ 37 — 4 · 3 ways for the two men and 8 · 7 for the two women: 12 · 56 = 672.

``check`` lists the choices."""
from itertools import permutations

PARAMS = {'men': 4, 'women': 8}
ANSWER = 672
VARIANTS = [{'men': 5}, {'women': 6}]


def solve(men=4, women=8):
    return men * (men - 1) * women * (women - 1)


def check(men=4, women=8):
    return sum(1 for _ in permutations(range(men), 2)) * sum(1 for _ in permutations(range(women), 2))
