"""ข้อ 39 — Σ 2(1/2)^(n − 1) − Σ (1/4)^(n − 1) = 4 − 4/3 = 8/3.

``check`` adds terms."""
from fractions import Fraction as F

PARAMS = {'q': 4}                               # q^(n − 1) below
ANSWER = F(8, 3)
VARIANTS = [{'q': 3}]


def solve(q=4):
    return F(2 * q, q - 2) - F(q, q - 1)


def check(q=4):
    return sum((2 ** n - 1) / q ** (n - 1) for n in range(1, 200))
