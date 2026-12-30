"""ข้อ 28 — 97 − 24 ÷ 8.

``check`` places the digits in every way; d lists the digits."""
from fractions import Fraction
from itertools import permutations

PARAMS = {'d': (2, 4, 7, 8, 9)}
ANSWER = 94
VARIANTS = [{'d': (1, 2, 6, 7, 9)}]


def solve(d=(2, 4, 7, 8, 9)):
    best = 0
    for a in d:
        for b in d:
            rest = [x for x in d if x not in (a, b)]
            if a != b:
                for z in rest:
                    x, y = (r for r in rest if r != z)
                    for two in (10 * x + y, 10 * y + x):
                        if two % z == 0:
                            best = max(best, 10 * a + b - two // z)
    return best


def check(d=(2, 4, 7, 8, 9)):
    return max(int(10 * a + b - Fraction(10 * c + e, f)) for a, b, c, e, f in permutations(d) if (10 * c + e) % f == 0 and 10 * a + b > (10 * c + e) // f)

