"""ข้อ 2 — real coefficients put −2i beside 2i, so x² + 4 divides P: P = (x² + 4)(2x + 3) = 2x³ + 3x² + 8x + 12 and
P(1) = 5·5 = 25.

P = lead·x³ + ax² + bx + const with root r·i. ``check`` instead solves the real and imaginary parts of P(ri) = 0 for a
and b."""
from fractions import Fraction

PARAMS = {'lead': 2, 'const': 12, 'r': 2}
ANSWER = 25
VARIANTS = [{'lead': 1, 'const': 18, 'r': 3}, {'lead': 3, 'const': 4, 'r': 1}, {'const': -8}]


def solve(lead=2, const=12, r=2):
    return (1 + r * r) * (lead + Fraction(const, r * r))


def check(lead=2, const=12, r=2):
    # P(ri) = −lead·r³ i − a r² + b r i + const: real part −a r² + const = 0, imaginary part −lead r³ + b r = 0
    a = Fraction(const, r * r)
    b = Fraction(lead * r ** 3, r)
    z = complex(0, r)
    assert abs(lead * z ** 3 + float(a) * z ** 2 + float(b) * z + const) < 1e-9
    return lead + a + b + const
