"""ข้อ 59 — OP = (11/25)(3, 4) and OQ = (−8/25, 6/25): the difference is (41/25, 38/25).

``check`` reflects A in the line OB; ax is the first coordinate of A."""
from cmath import exp, phase

PARAMS = {'ax': 1}
ANSWER = (41 / 25, 38 / 25)
VARIANTS = [{'ax': 6}]


def solve(ax=1):
    t = (3 * ax + 8) / 25
    return 2 * t * 3 - ax, 2 * t * 4 - 2


def check(ax=1):
    turn = exp(2j * phase(complex(3, 4)))
    image = turn * complex(ax, 2).conjugate()
    return round(image.real, 9), round(image.imag, 9)
