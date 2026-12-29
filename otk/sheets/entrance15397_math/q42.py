"""ข้อ 42 — The pairs of beds in one room are 3 + 1 + 1 of 28.

``check`` puts the two women in each pair of different beds."""
from itertools import permutations

PARAMS = {'rooms': (3, 2, 2, 1)}
ANSWER = 5 / 28
VARIANTS = [{'rooms': (2, 2, 2, 2)}]


def solve(rooms=(3, 2, 2, 1)):
    return sum(r * (r - 1) for r in rooms) / 56


def check(rooms=(3, 2, 2, 1)):
    beds = [i for i, r in enumerate(rooms) for _ in range(r)]
    v = [a == b for a, b in permutations(beds, 2)]
    return sum(v) / len(v)
