"""ข้อ 3 — |w| = −w needs w = (x − 1)/(x + 3) ≤ 0, so −3 < x ≤ 1 and −2 − 1 + 0 + 1 = −2.

The equation is |(x − a)/(x + b)| = (a − x)/(x + b). ``check`` tries every integer in a wide range."""
from fractions import Fraction

PARAMS = {'a': 1, 'b': 3}
ANSWER = -2
VARIANTS = [{'a': 4}, {'b': 6}, {'a': -2, 'b': 7}]


def solve(a=1, b=3):
    first, count = 1 - b, a + b                  # x runs over −b + 1, …, a
    return count * (first + a) // 2


def check(a=1, b=3):
    return sum(x for x in range(-200, 201)
               if x != -b and abs(Fraction(x - a, x + b)) == Fraction(a - x, x + b))
