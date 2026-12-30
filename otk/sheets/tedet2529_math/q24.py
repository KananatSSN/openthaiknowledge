"""ข้อ 24 — The radii are 30, 20 and 10: 240² − 16,800π.

``check`` solves for the radii and adds the parts of the circles; r is the 10 cm."""
from fractions import Fraction

PARAMS = {'r': 10}
ANSWER = 408
VARIANTS = [{'r': 20}]


def solve(r=10):
    R, m = 3 * r, 2 * r
    side = 8 * R
    b = 12 * R * R + 12 * m * m + 12 * r * r
    return Fraction(side * side - b, 100)


def check(r=10):
    # columns: 8R = side; rows: 6R + 6r = side; between small circles: 2R = 2r + 2m
    R = next(x for x in range(r, 100 * r) if 8 * x == 6 * x + 6 * r)
    m = R - r
    if (R + r) ** 2 + R * R != (R + m) ** 2:     # the middle circles touch the big ones
        return None
    side = 8 * R
    part = lambda v: Fraction(1, 2) if v in (0, side) else 1
    b = Fraction(0)
    for row in range(5):
        for col in range(4):
            b += part(col * 2 * (R + r)) * part(row * 2 * R) * R * R
        for col in range(3):
            b += part(row * 2 * R) * r * r
            b += m * m if row < 4 else 0
    return (side * side - b) / 100

