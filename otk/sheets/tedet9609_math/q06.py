"""ข้อ 6 — 4/5, 4/6 and 5/6.

``check`` compares by doubling; c lists the cards."""
from itertools import combinations
from fractions import Fraction

PARAMS = {'c': (1, 2, 4, 5, 6)}
ANSWER = 3
VARIANTS = [{'c': (1, 3, 4, 5, 6)}]


def solve(c=(1, 2, 4, 5, 6)):
    return len({Fraction(a, b) for a, b in combinations(sorted(c), 2) if Fraction(a, b) > Fraction(1, 2)})


def check(c=(1, 2, 4, 5, 6)):
    return sum(b < 2 * a for a in c for b in c if a < b)

