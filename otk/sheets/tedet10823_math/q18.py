"""ข้อ 18 — The light falls 60 − 45 = 15 cm on a way of 60 cm: 100 cm give 400.

``check`` follows the ray from the top; u is the 30."""
from fractions import Fraction

PARAMS = {'u': 30}
ANSWER = 400
VARIANTS = [{'u': 20}]


def solve(u=30):
    return 100 * (45 + 15) / (60 - 15 - u)


def check(u=30):
    drop = Fraction(60 - 15 - u, 45 + 15)
    assert 60 - 45 * drop > 15                    # the ray passes over the edge of the step
    x = 0
    while 100 - x * drop > 0:
        x += 1
    return x

