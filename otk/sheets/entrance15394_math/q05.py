"""ข้อ 5 — The remainders of 2, 5, 6, 7, 8 are 2, 1, 2, 3, 0: 2 and 6 share one. The others never repeat.

``check`` computes the five values of each rule."""
from itertools import combinations
from math import pi, sin

PARAMS = {'D': (2, 5, 6, 7, 8)}
ANSWER = '4'
VARIANTS = [{'D': (0, 2, 4, 6)}]


def solve(D=(2, 5, 6, 7, 8)):
    rules = (lambda a, b: (a + b) % 12 == 4 or (a - b) % 12 == 0, lambda a, b: a + b == 4,
             lambda a, b: a + b == 4, lambda a, b: (a - b) % 4 == 0)
    return ', '.join(str(i) for i, r in enumerate(rules, 1) if any(r(a, b) for a, b in combinations(D, 2)))


def check(D=(2, 5, 6, 7, 8)):
    rules = (lambda x: round(sin(pi / 6 * (x - 5)), 9), lambda x: abs(x - 2), lambda x: x * x - 4 * x, lambda x: x % 4)
    return ', '.join(str(i) for i, r in enumerate(rules, 1) if len({r(x) for x in D}) < len(D))
