"""ข้อ 48 — P − Q = c(x − 1)(x − 2)…(x − 2551) with c·2551! = 1, and at 0 it is c·(−1)²⁵⁵¹·2551! = −1.

2551 is ``n``. ``check`` multiplies the factors."""
from fractions import Fraction

PARAMS = {'n': 2551}
ANSWER = -1
VARIANTS = [{'n': 2}, {'n': 3}, {'n': 10}]


def solve(n):
    return (-1) ** n


def check(n):
    top = bottom = 1
    for k in range(1, n + 1):
        top *= 0 - k
        bottom *= n + 1 - k
    return Fraction(top, bottom)
