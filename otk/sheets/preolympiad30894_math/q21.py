"""ข้อ 21 — 2 + ½ = 5/2, 2 + 2/5 = 12/5, 2 + 5/12 = 29/12.

Every 2 is ``n``. ``check`` uses the recurrence for convergents."""
from fractions import Fraction

PARAMS = {'n': 2}
ANSWER = Fraction(29, 12)
VARIANTS = [{'n': 1}, {'n': 3}, {'n': 5}]


def solve(n=2):
    x = Fraction(n)
    for _ in range(3):
        x = n + 1 / x
    return x


def check(n=2):
    p0, p1, q0, q1 = 1, n, 0, 1
    for _ in range(3):
        p0, p1, q0, q1 = p1, n * p1 + p0, q1, n * q1 + q0
    return Fraction(p1, q1)
