"""ข้อ 22 — 875 ÷ 23.

``check`` takes the largest number for each divisor; c lists the cards."""
from fractions import Fraction
from itertools import permutations

PARAMS = {'c': (2, 3, 5, 7, 8)}
ANSWER = 1
VARIANTS = [{'c': (2, 4, 5, 7, 9)}]


def solve(c=(2, 3, 5, 7, 8)):
    best = max(permutations(c), key=lambda t: Fraction(100 * t[0] + 10 * t[1] + t[2], 10 * t[3] + t[4]))
    return (100 * best[0] + 10 * best[1] + best[2]) % (10 * best[3] + best[4])


def check(c=(2, 3, 5, 7, 8)):
    ways = []
    for a in c:
        for b in c:
            if a != b:
                x, y, z = sorted(set(c) - {a, b}, reverse=True)
                ways.append(((100 * x + 10 * y + z) / (10 * a + b), 100 * x + 10 * y + z, 10 * a + b))
    _, n, d = max(ways)
    return n - n // d * d

