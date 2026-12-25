"""ข้อ 29 — ก needs 4(3a + 2b) > 3(2a + 3b), that is 6a > b, which can fail. ข: adding c to the top and bottom of a fraction below 1
makes it larger. Only ข.

``first`` are the coefficients 4, 3 of c in ก and ``second`` the 1, 1 in ข. ``check`` tests a grid of a < b and c."""
from fractions import Fraction

PARAMS = {'first': (4, 3), 'second': (1, 1)}
ANSWER = 'ข'
VARIANTS = [{'first': (3, 2)}, {'second': (1, 2)}, {'first': (5, 3), 'second': (2, 3)}]


def solve(first, second):
    # (2a + 3b)/(3a + 2b) takes every value between 1 and 3/2
    one = 2 * first[0] >= 3 * first[1]
    two = second[0] >= second[1]
    return ('ก' if one else '') + ('ข' if two else '') or 'ไม่มี'


def check(first, second):
    one = two = True
    for b in (1.001, 1.1, 1.5, 2, 4, 10, 100, 10 ** 5):
        b = Fraction(b)
        for c in (Fraction(1, 100), 1, 50):
            p, q = 2 + 3 * b, 3 + 2 * b                  # a = 1
            one &= (p + first[0] * c) / (q + first[1] * c) > p / q
            two &= (q + second[0] * c) / (p + second[1] * c) > q / p
    return ('ก' if one else '') + ('ข' if two else '') or 'ไม่มี'
