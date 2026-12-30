"""ข้อ 7 — The radii are 8, 4 and 2 m: 6 · (8 − 2).

``check`` places the circles; r is the radius 8."""
from fractions import Fraction

PARAMS = {'r': 8}
ANSWER = 36
VARIANTS = [{'r': 12}]


def solve(r=8):
    return 2 * 3 * (r - Fraction(r, 4))


def check(r=8):
    # all circles touch at the right end; each next one begins at the centre before
    right, centre = Fraction(r), Fraction(0)
    round_big = 3 * (right - -r)
    for _ in range(2):
        left = centre
        centre = (left + right) / 2
    return round_big - 3 * (right - left)

