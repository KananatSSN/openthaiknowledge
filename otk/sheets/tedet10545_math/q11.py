"""ข้อ 11 — 87.5 ÷ 2.5.

``check`` splits the cards by size; c is the cards."""
from fractions import Fraction
from itertools import permutations

PARAMS = {'c': [8, 7, 5, 5, 2]}
ANSWER = 35
VARIANTS = [{'c': [9, 6, 3, 4, 1]}]


def solve(c=[8, 7, 5, 5, 2]):
    best = 0
    for p in permutations(c):
        a, b, u, d, e = p
        x, y = 100 * a + 10 * b + u, 10 * d + e
        if x > 10 and y > 10:
            best = max(best, Fraction(x, y), Fraction(y, x))
    return best


def check(c=[8, 7, 5, 5, 2]):
    s = sorted(c)
    # the divisor starts with the smallest card; every choice of its second card
    return max(Fraction(int(''.join(str(k) for k in sorted((s[i] for i in range(1, 5) if i != j), reverse=True))), 10 * s[0] + s[j]) for j in range(1, 5))

