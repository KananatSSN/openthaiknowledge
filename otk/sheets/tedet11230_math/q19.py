"""ข้อ 19 — 150 + 20 is half of 340, and 340 − 50 half of 580.

``check`` tries the lengths; r is the 50 km left."""
from fractions import Fraction

PARAMS = {'r': 50}
ANSWER = 580
VARIANTS = [{'r': 80}]


def solve(r=50):
    x = 2 * (100 + r + 20)
    return 2 * (x - 50)


def check(r=50):
    for t in range(100, 5000):
        x = Fraction(t)
        x -= x / 2 - 50
        x -= x / 2 + 20
        x -= 100
        if x == r:
            return t
    return None

