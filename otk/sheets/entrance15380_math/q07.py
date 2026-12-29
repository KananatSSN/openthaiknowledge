"""ข้อ 7 — 5! circles, less 2 · 48 with a pair together, plus 24 with both pairs together.

``check`` lists the circles, one flag held still."""
from itertools import permutations
from math import factorial

PARAMS = {'n': 6}                               # two pairs and n − 4 single colours
ANSWER = 48
VARIANTS = [{'n': 5}, {'n': 7}]


def solve(n=6):
    return factorial(n - 1) - 2 * 2 * factorial(n - 2) + 4 * factorial(n - 3)


def check(n=6):
    colours = ['W', 'W', 'R', 'R'] + [str(k) for k in range(n - 4)]
    count = 0
    for rest in permutations(range(1, n)):
        ring = [colours[i] for i in (0, *rest)]
        count += all(ring[i] != ring[i - 1] for i in range(n))
    return count
