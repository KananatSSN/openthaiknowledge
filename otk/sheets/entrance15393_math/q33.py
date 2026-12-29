"""ข้อ 33 — Red and white together: 2·5! = 240; red between white and blue: 2·4! = 48.

``check`` lists the circles with red fixed."""
from itertools import permutations
from math import factorial

PARAMS = {'n': 7}
ANSWER = 192
VARIANTS = [{'n': 6}]


def solve(n=7):
    return 2 * factorial(n - 2) - 2 * factorial(n - 3)


def check(n=7):
    return sum(0 in (p[0], p[-1]) and 1 not in (p[0], p[-1]) for p in permutations(range(n - 1)))
