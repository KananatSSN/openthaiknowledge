"""ข้อ 15 — z₁ = 3/5 + 4i/5, 2z₂ = 5 − 3 − 4i, z₂ = 1 − 2i and its conjugate is 1 + 2i.

The right side is ``c`` = 5. The answer is (real, imaginary). ``check`` uses complex numbers."""
from fractions import Fraction

PARAMS = {'c': 5}
ANSWER = (1, 2)
VARIANTS = [{'c': 0}, {'c': 3}, {'c': -7}]


def solve(c):
    return Fraction(c - 3, 2), 2


def check(c):
    z1 = 1 / complex(0.6, -0.8)
    z = ((c - 5 * z1) / 2).conjugate()
    return z.real, z.imag
