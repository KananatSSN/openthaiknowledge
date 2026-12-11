"""ข้อ 11 — a = 32, b = 1.5¹⁰ ≈ 57.7, c = (8/5)¹⁰ = 1.6¹⁰ ≈ 110: a < b < c.

The answer is the names in increasing order. ``solve`` compares logarithms; ``check`` compares exact Fractions."""

import math
from fractions import Fraction as F

PARAMS = {'nums': (('a', F(2), 5), ('b', F(3, 2), 10), ('c', F(8, 5), 10))}
ANSWER = ('a', 'b', 'c')
VARIANTS = [{'nums': (('a', F(2), 7), ('b', F(3, 2), 10), ('c', F(8, 5), 10))},
            {'nums': (('a', F(3), 4), ('b', F(5, 4), 20), ('c', F(4, 3), 15))},
            {'nums': (('a', F(10), 2), ('b', F(9, 4), 6), ('c', F(7, 5), 13))}]


def solve(nums=PARAMS['nums']):
    return tuple(n for n, b, e in sorted(nums, key=lambda t: t[2] * math.log(t[1])))


def check(nums=PARAMS['nums']):
    return tuple(n for n, b, e in sorted(nums, key=lambda t: t[1] ** t[2]))
