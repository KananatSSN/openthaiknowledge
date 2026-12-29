"""ข้อ 16 — 2 + 1 = 3 of the 20 people ate more than 4 pieces: 15%.

``dots`` are the dots over 1 to 6. ``check`` lists the people."""
from fractions import Fraction

PARAMS = {'dots': (2, 5, 6, 4, 2, 1), 'over': 4}
ANSWER = 15
VARIANTS = [{'over': 3}, {'over': 2}, {'dots': (1, 4, 5, 6, 5, 4)}]


def solve(dots=(2, 5, 6, 4, 2, 1), over=4):
    return Fraction(100 * sum(dots[over:]), sum(dots))


def check(dots=(2, 5, 6, 4, 2, 1), over=4):
    people = [k for k, d in enumerate(dots, 1) for _ in range(d)]
    return 100 - Fraction(100 * sum(p <= over for p in people), len(people))
