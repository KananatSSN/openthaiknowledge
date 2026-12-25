"""ข้อ 16 — (5·4·3)/(12·11·10) = 1/22.

``balls`` are the numbers of red, green and yellow balls. ``check`` lists the ordered draws."""
from fractions import Fraction
from itertools import permutations

PARAMS = {'balls': (5, 4, 3)}
ANSWER = Fraction(1, 22)
VARIANTS = [{'balls': (1, 1, 1)}, {'balls': (2, 3, 4)}, {'balls': (6, 1, 3)}]


def solve(balls):
    n = sum(balls)
    return Fraction(balls[0] * balls[1] * balls[2], n * (n - 1) * (n - 2))


def check(balls):
    bag = [k for k, n in enumerate(balls) for _ in range(n)]
    draws = list(permutations(bag, 3))
    return Fraction(draws.count((0, 1, 2)), len(draws))
