"""ข้อ 26 — (A − I)B = A with A − I = diag(1, −2), so B = diag(2, 1/2).

``check`` finds each entry of B from A + B = AB."""
from fractions import Fraction as F

PARAMS = {'p': 2, 'q': -1, 'k': F(1, 2)}
ANSWER = 0.25
VARIANTS = [{'q': 3}, {'p': 3}]


def solve(p=2, q=-1, k=F(1, 2)):
    return k * k * F(p, p - 1) * F(q, q - 1)


def check(p=2, q=-1, k=F(1, 2)):
    grid = [F(i, 12) for i in range(-60, 61)]
    a = next(v for v in grid if p + v == p * v)
    d = next(v for v in grid if q + v == q * v)
    b, = [v for v in grid if v == p * v]
    c, = [v for v in grid if v == q * v]
    return k * a * k * d - k * b * k * c
