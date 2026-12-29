"""ข้อ 23 — The groups must alternate, the larger one at both ends: 4!·3! = 144.

``check`` lists every order."""
import math
from itertools import permutations

PARAMS = {'g1': 3, 'g2': 4}
ANSWER = 144
VARIANTS = [{'g2': 3}, {'g1': 2, 'g2': 3}, {'g1': 2}]


def solve(g1=3, g2=4):
    patterns = {0: 2, 1: 1}.get(abs(g1 - g2), 0)
    return patterns * math.factorial(g1) * math.factorial(g2)


def check(g1=3, g2=4):
    return sum(all((a < g1) != (b < g1) for a, b in zip(p, p[1:])) for p in permutations(range(g1 + g2)))
