"""ข้อ 3 — In sixtieths: 140, 144, 75, 165, 155; the longest is ข้าวเหนียวเปียก. The answer is the option number.

``check`` compares exact fractions; r is the 3 of ข้าวเหนียวเปียก."""
from fractions import Fraction

PARAMS = {'r': 3}
ANSWER = 4
VARIANTS = [{'r': 1}]


def solve(r=3):
    return 4 if 120 + 15 * r > 155 else None


def check(r=3):
    v = [2 + Fraction(1, 3), Fraction(12, 5), Fraction(5, 4), 2 + Fraction(r, 4), Fraction(31, 12)]
    place = [1 + sum(y < x for y in v) for x in v]
    ok = (place[0] == 1, place[2] == 3, place[1] == 2, place[3] == 5)
    return next((k for k, w in enumerate(ok, 1) if w), None)

