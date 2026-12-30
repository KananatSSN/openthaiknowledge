"""ข้อ 11 — The midpoint of TM is (1, −2), and its distance from C(2, 5) is √50.

``check`` uses the median formula with the sides; cy is the 5 of C."""
from math import sqrt

PARAMS = {'cy': 5}
ANSWER = 50 ** 0.5
VARIANTS = [{'cy': 1}]


def solve(cy=5):
    return sqrt((2 - 1) ** 2 + (cy + 2) ** 2)


def check(cy=5):
    a2, b2 = (6 - 2) ** 2 + (-1 - cy) ** 2, (-4 - 2) ** 2 + (-3 - cy) ** 2
    side2 = 10 ** 2 + 2 ** 2
    return sqrt(2 * a2 + 2 * b2 - side2) / 2
