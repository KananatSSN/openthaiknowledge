"""ข้อ 38 — x² + 9y² = 12 and 81y⁴ − x⁴ = 120 give 9y² − x² = 10, and the expression is x² − 9y².

x² = 3(4 − 3y²) keeps the sum s = 12; the 120 is ``c``. ``check`` solves for x² and y²."""
from fractions import Fraction

PARAMS = {'c': 120}
ANSWER = 10
VARIANTS = [{'c': 60}, {'c': 36}, {'c': 132}]


def solve(c=120):
    return Fraction(c, 12)


def check(c=120):
    # u = x², v = 9y² = 12 − u and v² = c + u²
    u = Fraction(144 - c, 24)
    y2 = (12 - u) / 9
    assert (9 * y2) ** 2 == c + u * u
    return abs(4 * u - y2 - 3 * u - 8 * y2)
