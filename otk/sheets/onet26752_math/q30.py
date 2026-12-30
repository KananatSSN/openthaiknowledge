"""ข้อ 30 — n(n + 1)/2 = 55 gives n = 10.

``check`` counts the triangles from the lines through the top; s is the 55."""
from itertools import combinations
from math import isqrt

PARAMS = {'s': 55}
ANSWER = 10
VARIANTS = [{'s': 66}]


def solve(s=55):
    return (isqrt(8 * s + 1) - 1) // 2


def check(s=55):
    n = 1
    while len(list(combinations(range(n + 1), 2))) < s:         # two of the n + 1 lines bound a triangle
        n += 1
    return n
