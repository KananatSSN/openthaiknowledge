"""ข้อ 9 — 863.2 − 236.8 = 626.4.

``check`` builds every number; c lists the cards."""
from fractions import Fraction
from itertools import permutations

PARAMS = {'c': (2, 3, 6, 8)}
ANSWER = 6
VARIANTS = [{'c': (2, 4, 6, 8)}]


def solve(c=(2, 3, 6, 8)):
    up = sorted(c)
    value = lambda t: int(''.join(map(str, t)))
    return (value(up[::-1]) - value(up)) // 10 % 10


def check(c=(2, 3, 6, 8)):
    v = [Fraction(1000 * a + 100 * b + 10 * d + e, 10) for a, b, d, e in permutations(c)]
    return int(max(v) - min(v)) % 10

