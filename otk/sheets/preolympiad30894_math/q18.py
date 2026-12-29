"""ข้อ 18 — k = 5 and m = −2: both slopes are negative, their product is 10, and m < k.

The common point is (−2, q). The answer lists the true options. ``check`` uses points on the lines."""
from fractions import Fraction

PARAMS = {'q': 2}
ANSWER = 'ง'
VARIANTS = [{'q': 4}, {'q': 0}, {'q': 7}]


def solve(q=2):
    k, m = Fraction(q + 8, 2), Fraction(q + 2, -2)
    truth = {'ก': -k > 0, 'ข': m > 0, 'ค': -k * m == -1, 'ง': m < k}
    return ', '.join(o for o, t in truth.items() if t)


def check(q=2):
    # the lines cross the Y axis at −8 and −2; directions from (−2, q)
    u, v = (2, -8 - q), (2, -2 - q)
    k, m = Fraction(-8 - q, -2), Fraction(v[1], 2)
    truth = {'ก': u[1] > 0, 'ข': v[1] > 0, 'ค': u[0] * v[0] + u[1] * v[1] == 0, 'ง': m < k}
    return ', '.join(o for o, t in truth.items() if t)
