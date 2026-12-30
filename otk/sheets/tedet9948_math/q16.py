"""ข้อ 16 — B(2, −5), C(−2, 5) and D(−2, −5): 4 · 10/2.

``check`` moves the point as a complex number; x is the x-coordinate 2 of A."""
from fractions import Fraction

PARAMS = {'x': 2}
ANSWER = 20
VARIANTS = [{'x': 3}]


def solve(x=2):
    return Fraction(2 * x * 10, 2)


def check(x=2):
    A = x + 5j
    B, C, D = A - 10j, -A.conjugate(), A * 1j * 1j
    u, v = C - D, B - D
    return abs(u.real * v.imag - u.imag * v.real) / 2

