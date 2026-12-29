"""ข้อ 12 — The guesses are orders of 3, 2 and 2 equal letters: 7!/(3!2!2!) = 210, one of them right: 1/210.

``check`` lists the different orders."""
from fractions import Fraction
from itertools import permutations
from math import factorial, prod

PARAMS = {'groups': (3, 2, 2)}
ANSWER = Fraction(1, 210)
VARIANTS = [{'groups': (2, 2, 2)}, {'groups': (4, 2)}, {'groups': (3, 3, 1)}]


def solve(groups=(3, 2, 2)):
    return Fraction(prod(map(factorial, groups)), factorial(sum(groups)))


def check(groups=(3, 2, 2)):
    homes = ''.join(c * n for c, n in zip('CRN', groups))
    return Fraction(1, len(set(permutations(homes))))
