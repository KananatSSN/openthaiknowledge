"""ข้อ 9 — 12/0.6.

``check`` warms the air degree by degree; v is the speed 343."""
from fractions import Fraction

PARAMS = {'v': 343}
ANSWER = 20
VARIANTS = [{'v': 349}]


def solve(v=343):
    return Fraction(10 * (v - 331), 6)


def check(v=343):
    t, tenths = 0, 3310
    while tenths < 10 * v:
        t += 1
        tenths += 6
    return t if tenths == 10 * v else None

