"""ข้อ 26 — A woman president has chance 6/10, then a woman vice-president 5/9: 1/3.

``check`` lists the committees."""
from itertools import permutations

PARAMS = {'women': 6, 'men': 4}
ANSWER = 1 / 3
VARIANTS = [{'women': 5}, {'men': 3}]


def solve(women=6, men=4):
    n = women + men
    return women / n * (women - 1) / (n - 1)


def check(women=6, men=4):
    committees = list(permutations(range(women + men), 3))      # the women are 0, 1, …
    return sum(p < women and v < women for p, v, _ in committees) / len(committees)
