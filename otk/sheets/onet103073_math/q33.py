"""ข้อ 33 — 6/√48 = √3/2, so the square is 3/4; 3∛16 = 6∛2 = 2∛54, so the cube is 0: 0.75.

``check`` writes the cube roots as multiples of ∛2 and expands the square."""
from fractions import Fraction

PARAMS = {'m': 6, 'inside': 16, 'other': 54}
ANSWER = 0.75
VARIANTS = [{'m': 12}, {'inside': 2}, {'m': 18, 'other': 2}]


def solve(m=6, inside=16, other=54):
    return (m / 48 ** 0.5 - 3 ** 0.5) ** 2 + (3 * inside ** (1 / 3) - 2 * other ** (1 / 3)) ** 3


def check(m=6, inside=16, other=54):
    p, q = (next(k for k in range(1, 50) if 2 * k ** 3 == v) for v in (inside, other))
    square = Fraction(m * m, 48) - Fraction(m, 2) + 3      # (m/√48) · √3 = m/4
    return square + 2 * (3 * p - 2 * q) ** 3
