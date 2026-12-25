"""ข้อ 25 — u and v are not parallel, so a = b and −2a + 3 = 2b: a = ¾, in [½, 1).

3 is ``k``. ``check`` uses two vectors in coordinates."""
from fractions import Fraction

PARAMS = {'k': 3}
ANSWER = Fraction(3, 4)
VARIANTS = [{'k': 1}, {'k': 8}, {'k': -2}]


def solve(k):
    return Fraction(k, 4)


def check(k):
    u, v = (1, 2), (3, -1)
    p = [y - 2 * x for x, y in zip(u, v)]                 # a·p − b·q = −k·u
    q = [2 * x + y for x, y in zip(u, v)]
    return Fraction(-k * (u[0] * q[1] - u[1] * q[0]), p[0] * q[1] - p[1] * q[0])
