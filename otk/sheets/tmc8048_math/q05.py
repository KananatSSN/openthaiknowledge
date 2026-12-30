"""ข้อ 5 — The angle at C is a right angle, so sin A = cos B = 6/10 and the sum is 1.2.

``check`` finds the angles from the sides; bc is BC."""
from math import asin, cos, pi, sin

PARAMS = {'bc': 6}
ANSWER = 1.2
VARIANTS = [{'bc': 8}]


def solve(bc=6):
    return 2 * bc / 10


def check(bc=6):
    a = asin(bc / 10)
    return sin(a) + cos(pi / 2 - a)
