"""ข้อ 11 — 6 4/5 − 3 4/5.

``check`` sorts by the whole numbers and tries the proper fractions left; c lists the cards."""
from fractions import Fraction
from itertools import permutations

PARAMS = {'c': (3, 4, 4, 5, 5, 6)}
ANSWER = 3
VARIANTS = [{'c': (3, 4, 4, 5, 5, 7)}]


def solve(c=(3, 4, 4, 5, 5, 6)):
    best = 0
    for a, b, d, e, f, g in permutations(c):
        if b < d and f < g:
            best = max(best, Fraction(a * d + b, d) - Fraction(e * g + f, g))
    return best


def check(c=(3, 4, 4, 5, 5, 6)):
    best = 0
    for i, j in permutations(range(6), 2):
        rest = [c[k] for k in range(6) if k not in (i, j)]
        for k in range(1, 4):
            one, two = sorted((rest[0], rest[k])), sorted(rest[m] for m in range(1, 4) if m != k)
            if one[0] < one[1] and two[0] < two[1]:
                for x, y in ((one, two), (two, one)):
                    best = max(best, c[i] - c[j] + Fraction(*x) - Fraction(*y))
    return best

