"""ข้อ 15 — the data conflict, and the key prints "-". w⃗ = u⃗ + v⃗ gives |w⃗|² = 8 − 2 = 6, and the two angles give |u⃗|² = 16 and |v⃗|² = 2, a sum of
18 (choice 4). But |w⃗ − v⃗|² = 6 + 4 + 2 = 12, not 16, so no such vectors exist.

``dots`` are u⃗·w⃗ and v⃗·w⃗, and ``sin2`` the squares of the two sines. The answer is |u⃗|² + |v⃗|², or 'ไม่มีคำตอบ' when no vectors fit.
``check`` tries to place the vectors."""
import math
from fractions import Fraction

PARAMS = {'dots': (8, -2), 'sin2': (Fraction(1, 3), Fraction(2, 3))}
ANSWER = 'ไม่มีคำตอบ'
VARIANTS = [{'sin2': (Fraction(1, 3), Fraction(1, 2))}, {'dots': (3, 1), 'sin2': (Fraction(1, 4), Fraction(3, 4))},
            {'dots': (9, -3), 'sin2': (Fraction(1, 10), Fraction(1, 2))}]


def solve(dots, sin2):
    ww = sum(dots)
    uu, vv = (Fraction(d * d) / (ww * (1 - s)) for d, s in zip(dots, sin2))
    return uu + vv if uu == ww - 2 * dots[1] + vv else 'ไม่มีคำตอบ'


def check(dots, sin2):
    w = math.sqrt(sum(dots))                              # w along the x-axis
    ux, vx = dots[0] / w, dots[1] / w
    uy = abs(ux) * math.tan(math.asin(math.sqrt(sin2[0])))
    vy = abs(vx) * math.tan(math.asin(math.sqrt(sin2[1])))
    if abs(ux + vx - w) > 1e-9 or abs(uy - vy) > 1e-9:    # v has to undo the height of u
        return 'ไม่มีคำตอบ'
    return round(ux * ux + uy * uy + vx * vx + vy * vy, 9)
