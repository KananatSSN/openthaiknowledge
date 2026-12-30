"""ข้อ 9 — The point is (5, 3), and 3 · 5 + 2 · 3 = 21.

``check`` uses Cramer's rule and tests the lines; r is the 52."""
from fractions import Fraction

PARAMS = {'r': 52}
ANSWER = '3x + 2y − 21 = 0'
VARIANTS = [{'r': 33}]


def solve(r=52):
    # 3x + 2y − 21 = (−9r + 465 + …)/19 vanishes only for r = 52
    x, y = (459 - 7 * r) / 19, (6 * r - 255) / 19
    return '3x + 2y − 21 = 0' if abs(3 * x + 2 * y - 21) < 1e-9 else 'ไม่มี'


def check(r=52):
    det = 5 * 7 - 9 * 6
    x, y = Fraction(r * 7 - 9 * 51, det), Fraction(5 * 51 - 6 * r, det)
    lines = {'2x + 3y + 21 = 0': 2 * x + 3 * y + 21, '3x + 2y + 21 = 0': 3 * x + 2 * y + 21, '2x + 3y − 21 = 0': 2 * x + 3 * y - 21,
             '3x + 2y − 21 = 0': 3 * x + 2 * y - 21}
    return ', '.join(k for k, v in lines.items() if v == 0) or 'ไม่มี'
