"""ข้อ 12 — 3x + y = 2 and x − y = 3: x = 5/4, y = −7/4, and 2|x² − y²| = 3.

``check`` puts the values back into the equation."""
from fractions import Fraction

PARAMS = {'im': 3}
ANSWER = 3
VARIANTS = [{'im': 5}]


def solve(im=3):
    x = Fraction(2 + im, 4)
    y = x - im
    return 2 * abs(x * x - y * y)


def check(im=3):
    for k in range(-400, 401):
        x = k / 8
        y = 2 - 3 * x
        if abs(complex(2 ** (3 * x + y), x - y) - complex(4, im)) < 1e-9:
            return 2 * abs((x - y) * (x + y))
    raise ValueError('no solution')
