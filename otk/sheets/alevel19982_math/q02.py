"""ข้อ 2 — |2x + 3| < 2|x − 5| gives x < 7/4, so the largest whole number in A is 1; ข and ค hold.

ค says that "every x in A is in B" is false. The answer lists the correct statements.
``check`` lists the members of A in a wide range."""
import math
from fractions import Fraction

PARAMS = {'a': 3, 'b': 5}
ANSWER = 'ข, ค'
VARIANTS = [{'a': 9}, {'a': 7}, {'a': 1}]


def solve(a=3, b=5):
    top = math.ceil(Fraction(2 * b - a, 4)) - 1  # x < (2b − a)/4; no lower bound
    return ', '.join(k for k, t in (('ก', top == 0), ('ข', True), ('ค', True)) if t)


def check(a=3, b=5):
    A = [x for x in range(-500, 501) if abs(2 * x + a) < 2 * abs(x - b)]
    outside = [x for x in A if not 0 < x < 5]
    return ', '.join(k for k, t in (('ก', max(A) == 0), ('ข', outside[:300] == list(range(-500, -200))),
                                    ('ค', bool(outside))) if t)
