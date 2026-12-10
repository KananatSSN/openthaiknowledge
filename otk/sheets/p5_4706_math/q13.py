"""ข้อ 13 — 275 cm used and 450 cm left: 725 cm = 7.25 m (option 1).

The answer is the rope's length in metres. ``check`` splits the centimetres into metres and remainder."""

from fractions import Fraction

PARAMS = {'used': 275, 'left': 450}
ANSWER = 7.25
VARIANTS = [{'used': 180}, {'left': 520}, {'used': 95, 'left': 330}]


def solve(used=275, left=450):
    v = Fraction(used + left, 100)
    return int(v) if v.denominator == 1 else float(v)


def check(used=275, left=450):
    m, cm = divmod(used + left, 100)
    return m + cm / 100
