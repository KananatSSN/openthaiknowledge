"""ข้อ 13 — |3 − 2x| = 4|2 + x| at x = −11/2 and −5/6, and between them the quotient is 4 or more.

``check`` tests twelfths."""
from fractions import Fraction as F

PARAMS = {'k': 4}
ANSWER = '3'
VARIANTS = [{'k': 3}]


def solve(k=4):
    return '3' if (F(-2 * k - 3, k - 2), F(3 - 2 * k, k + 2)) == (F(-11, 2), F(-5, 6)) else 'ไม่มี'


def check(k=4):
    G = [F(j, 12) for j in range(-240, 241)]
    A = [x for x in G if x != -2 and abs((3 - 2 * x) / (2 + x)) < k]
    a, b = F(-11, 2), F(-5, 6)
    opts = (lambda x: a < x < b or x > b, lambda x: x < -11 or x > b, lambda x: x < a or x > b, lambda x: x < F(-3, 2) or x > b)
    return ', '.join(str(i) for i, o in enumerate(opts, 1) if A == [x for x in G if o(x)]) or 'ไม่มี'
