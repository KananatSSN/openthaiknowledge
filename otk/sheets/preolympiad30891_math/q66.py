"""ข้อ 66 — The half-perimeters are x + 23 and 7x − 7, equal at x = 5.

Rectangles 3x + 1 by a − 2x and 4x by 3x − b, from the figure. ``check`` walks round each rectangle."""
from fractions import Fraction

PARAMS = {'a': 22, 'b': 7}
ANSWER = 5
VARIANTS = [{'a': 28}, {'b': 1}, {'a': 16, 'b': 10}]


def solve(a=22, b=7):
    return Fraction(a + 1 + b, 6)


def check(a=22, b=7):
    def around(sides):
        return sum(sides) + sum(sides)

    return next(x for x in (Fraction(i, 6) for i in range(1, 300))
                if around((3 * x + 1, a - 2 * x)) == around((4 * x, 3 * x - b)))
