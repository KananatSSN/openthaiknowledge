"""ข้อ 27 — 128 times the shaded triangle.

``check`` follows the length on the diagonal; f is the number of folds of the corner."""
from fractions import Fraction

PARAMS = {'f': 3}
ANSWER = 384
VARIANTS = [{'f': 2}]


def solve(f=3):
    # the first fold cuts off one eighth, every next fold a quarter of that
    return 3 * 8 * 4 ** (f - 1)


def check(f=3):
    # half diagonal d: the square is 2d², a corner piece of height h is h²
    d = Fraction(1)
    h = d
    for _ in range(f):
        h /= 2
    return 3 * 2 * d * d / (h * h)

