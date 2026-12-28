"""ข้อ 9 — x³ + ax² + bx + 30 = (x² − 4x + 5)(x + 6), so a = 2, b = −19 and a + b = −17.

The factor is x² + px + q (no real roots). ``check`` puts a complex root into the cubic."""
import cmath

PARAMS = {'p': -4, 'q': 5, 'c': 30}
ANSWER = -17
VARIANTS = [{'p': -2, 'c': 20}, {'p': 2, 'q': 2, 'c': 6}, {'p': -6, 'q': 10, 'c': 20}]


def solve(p=-4, q=5, c=30):
    m = c / q
    return (m + p) + (p * m + q)


def check(p=-4, q=5, c=30):
    z = (-p + cmath.sqrt(p * p - 4 * q)) / 2     # a z² + b z = −z³ − c, real and imaginary parts
    z2, rhs = z * z, -z ** 3 - c
    det = z2.real * z.imag - z.real * z2.imag
    a = (rhs.real * z.imag - z.real * rhs.imag) / det
    b = (z2.real * rhs.imag - rhs.real * z2.imag) / det
    return a + b
