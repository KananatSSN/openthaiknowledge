"""ข้อ 9 — Three proper fractions, three whole numbers each.

``check`` looks at values; c lists the cards."""
from itertools import permutations

PARAMS = {'c': (3, 5, 6, 7, 9)}
ANSWER = 9
VARIANTS = [{'c': (3, 5, 7, 8, 9)}]


def solve(c=(3, 5, 6, 7, 9)):
    small = sum(x < 7 for x in c)
    return small * (len(c) - 2)


def check(c=(3, 5, 6, 7, 9)):
    return len({a * 7 + b for a, b, d in permutations(c, 3) if d == 7 and b < d})

