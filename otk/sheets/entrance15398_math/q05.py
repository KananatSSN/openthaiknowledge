"""ข้อ 5 — x = 0 gives the first half of 4, and |x² − 1| < 0 never holds. A numerator of 0 makes only the number 0, so 3 is false ↔ true.

``check`` evaluates them on a grid, with √5 as the irrational number."""
from fractions import Fraction as F
from math import sqrt

PARAMS = {'infinite': True}                     # statement 3 says infinite, or finite
ANSWER = '4'
VARIANTS = [{'infinite': False}]


def solve(infinite=True):
    return '4' if infinite else '3, 4'


def check(infinite=True):
    X = [k / 4 for k in range(-60, 61)]
    one = not sqrt(5) > sqrt(2) or all(x * x <= 9 or x > 3 for x in X)
    two = all(x == int(x) or abs(x + 3) > 8 for x in X)
    zero = [len({F(0, q) for q in range(1, n)}) for n in (10, 100)]                # the set does not grow
    three = ((zero[0] < zero[1]) if infinite else zero[0] == zero[1]) == any(x * x <= x or x * x + x + 1 == 0 for x in X)
    four = any(x ** 3 + 5 * x - 1 < 4 for x in X) and all(not abs(x * x - 1) < 0 or x >= -2 for x in X)
    return ', '.join(str(i) for i, v in enumerate((one, two, three, four), 1) if v)
