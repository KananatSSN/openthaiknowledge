"""ข้อ 13 — B = (4, −2) and C = (2, −4).

``check`` turns A with complex numbers; y is the 4 of A."""
from fractions import Fraction

PARAMS = {'y': 4}
ANSWER = 8
VARIANTS = [{'y': 5}]


def solve(y=4):
    bx = y                                       # A turned is (y, −2)
    return Fraction(2 * y * abs(bx - 2), 2)


def check(y=4):
    A = complex(2, y)
    B, C = A * -1j, A.conjugate()
    u, v = B - A, C - A
    return abs(u.real * v.imag - u.imag * v.real) / 2

