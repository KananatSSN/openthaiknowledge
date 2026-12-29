"""ข้อ 18 — One red, one of 2 blue and one of the 5 other balls: 1 · 2 · 5/C(10, 3) = 1/12.

``check`` lists the draws."""
from itertools import combinations
from math import comb

PARAMS = {'red': 1, 'blue': 2, 'white': 2, 'total': 10}
ANSWER = 1 / 12
VARIANTS = [{'white': 3}, {'blue': 3}]


def solve(red=1, blue=2, white=2, total=10):
    return red * blue * (total - red - blue - white) / comb(total, 3)


def check(red=1, blue=2, white=2, total=10):
    balls = 'r' * red + 'b' * blue + 'w' * white
    balls += 'o' * (total - len(balls))
    draws = list(combinations(balls, 3))
    return sum(d.count('r') == 1 and d.count('b') == 1 and 'w' not in d for d in draws) / len(draws)
