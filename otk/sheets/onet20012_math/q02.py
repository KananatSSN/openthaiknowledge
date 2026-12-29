"""ข้อ 2 — 100¹⁰ = 10²⁰; (−4)^(2/5) = ⁵√16 = ⁵√(2⁴); and (1/27)^(4/3) = 1/81 < 81: ข and ค are right.

``square`` is the 100 of ก and ``base`` the −4 of ข. The answer lists the correct statements.
``check`` compares logarithms."""
import math
from fractions import Fraction

PARAMS = {'square': 100, 'base': -4}
ANSWER = 'ข, ค'
VARIANTS = [{'square': 10 ** 10}, {'base': -2}, {'base': -8, 'square': 10 ** 10}]


def solve(square=100, base=-4):
    return ', '.join(k for k, t in (('ก', square ** 10 == 10 ** 100), ('ข', base ** 2 == 2 ** 4),
                                    ('ค', Fraction(1, 27) ** 4 < 27 ** 4)) if t)


def check(square=100, base=-4):
    small = math.log(1 / 27)
    return ', '.join(k for k, t in (('ก', abs(10 * math.log10(square) - 100) < 1e-9),
                                    ('ข', abs(2 / 5 * math.log2(abs(base)) - 4 / 5) < 1e-9),
                                    ('ค', 4 * small / 3 < -4 / 3 * small)) if t)
