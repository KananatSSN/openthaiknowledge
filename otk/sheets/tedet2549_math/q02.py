"""ข้อ 2 — E = 4/3 of the result is the largest. The answer is the option number.

``check`` solves each for the result 1; o is the order of the printed options."""
from fractions import Fraction

PARAMS = {'o': (0, 1, 2, 3, 4)}
ANSWER = 5
VARIANTS = [{'o': (0, 4, 2, 3, 1)}]


def solve(o=(0, 1, 2, 3, 4)):
    x = (Fraction(85, 100), Fraction(5, 6), Fraction(5, 4), Fraction(92, 100), Fraction(4, 3))
    return o.index(x.index(max(x))) + 1


def check(o=(0, 1, 2, 3, 4)):
    rule = (lambda v: v / 0.85, lambda v: v * 1.2, lambda v: v / 1.25, lambda v: v / 0.92, lambda v: v * 0.75)
    # the number that gives the least result when all are 1 must itself be the largest
    result = [rule[i](1.0) for i in o]
    return result.index(min(result)) + 1

