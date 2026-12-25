"""ข้อ 27 — 16(x + 1)² − 9(y − 2)² = 144: the asymptotes y − 2 = ±(4/3)(x + 1) meet y = 0 at x = −1 ∓ 3/2, 3 apart.

``e`` is the 36 of 36y. ``check`` takes the centre from the equation and makes the leading part 0."""
import math
from fractions import Fraction

PARAMS = {'e': 36}
ANSWER = 3
VARIANTS = [{'e': 18}, {'e': 72}, {'e': -54}]


def solve(e):
    return abs(Fraction(e, 18)) * Fraction(3, 4) * 2


def check(e):
    h, k = -32 / (2 * 16), e / (2 * 9)
    # 16(x − h)² − 9(y − k)² = 0 at y = 0
    a, b, c = 16, -32 * h, 16 * h * h - 9 * k * k
    d = math.sqrt(b * b - 4 * a * c)
    return ((-b + d) - (-b - d)) / (2 * a)
