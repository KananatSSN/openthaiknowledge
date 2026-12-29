"""ข้อ 38 — If 10 is the hypotenuse x = 8 (area 24); if x is, x² = (x − 2)² + 100 gives x = 26 (area 120): 26.

``check`` tries values of x."""
import math
from fractions import Fraction

PARAMS = {'less': 2, 'side': 10}
ANSWER = 26
VARIANTS = [{'less': 1, 'side': 5}, {'less': 4, 'side': 20}, {'less': 7, 'side': 13}]


def solve(less=2, side=10):
    # x the hypotenuse, or side the hypotenuse with legs x and x − less
    first = Fraction(side ** 2 + less ** 2, 2 * less)
    second = (less + math.sqrt(2 * side ** 2 - less ** 2)) / 2
    return first if side * (first - less) > second * (second - less) else second


def check(less=2, side=10):
    best = max((min(a, b, c) * sorted((a, b, c))[1], x) for x in (Fraction(n, 2 * less) for n in range(1, 4000))
               if x > less for a, b, c in [(x - less, x, Fraction(side))]
               if sum(v * v for v in (a, b, c)) == 2 * max(a, b, c) ** 2)
    return best[1]
