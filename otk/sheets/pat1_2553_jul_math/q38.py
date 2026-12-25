"""ข้อ 38 — f(x) = −x² + 2x + 4, f(2) = 4 and f′(2) = −2, so h′(2) = −2·5 + 4·5 = 10.

``top``, ``g`` and ``dg`` are the 5, 5 and 5. ``check`` takes the derivative of the product numerically."""
from fractions import Fraction

PARAMS = {'top': 5, 'g': 5, 'dg': 5}
ANSWER = 10
VARIANTS = [{'top': 1}, {'g': 0}, {'top': 7, 'g': 3, 'dg': -2}]


def solve(top, g, dg):
    return -2 * g + (top - 1) * dg


def check(top, g, dg):
    e = Fraction(1, 1000)
    f = lambda x: top - (x - 1) ** 2
    h = lambda x: f(x) * (g + dg * (x - 2))
    three = (h(2 + e) - h(2 - e)) / (2 * e)
    two = (h(2 + 2 * e) - h(2 - 2 * e)) / (4 * e)
    return (4 * three - two) / 3                          # exact for a cubic
