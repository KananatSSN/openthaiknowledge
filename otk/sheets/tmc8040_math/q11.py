"""ข้อ 11 — The digits in odd and even places must have equal sums, {1, 4} and {2, 3}: 2 · 2 · 2 = 8 of the 24 numbers.

``check`` divides all numbers; last is the fourth card."""
from itertools import permutations

PARAMS = {'last': 4}
ANSWER = 8 / 24
VARIANTS = [{'last': 6}]


def solve(last=4):
    return sum((a + c - b - d) % 11 == 0 for a, b, c, d in permutations((1, 2, 3, last))) / 24


def check(last=4):
    return sum(int(''.join(map(str, p))) % 11 == 0 for p in permutations((1, 2, 3, last))) / 24
