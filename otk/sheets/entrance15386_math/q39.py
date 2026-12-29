"""ข้อ 39 — M = (0, 3), and √8 along AB is (±2, ∓2): (2, 1) and (−2, 5).

``check`` tests every option on the line and the circle."""
from math import sqrt

PARAMS = {'r2': 8}
ANSWER = '1'
VARIANTS = [{'r2': 18}]
_O = ((2, 1), (2, 5), (sqrt(2), 3 - sqrt(6)), (sqrt(3), 3 - sqrt(5)))


def solve(r2=8):
    d = sqrt(r2 / 2)
    return ', '.join(str(i) for i, (x, y) in enumerate(_O, 1) if (abs(x - d) < 1e-9 and abs(y - 3 + d) < 1e-9)) or 'ไม่มี'


def check(r2=8):
    def on(x, y):
        return abs((4 - 2) * (x - 1) - (-1 - 1) * (y - 2)) < 1e-9 and abs(x * x + (y - 3) ** 2 - r2) < 1e-9
    return ', '.join(str(i) for i, p in enumerate(_O, 1) if on(*p)) or 'ไม่มี'
