"""ข้อ 18 — The normal at (2, −1) meets the Y axis at (0, 1/2), and r² = 25/4: x² + y² − y = 6.

``check`` tests the options: the point, and the distance from the centre to the line."""
from math import sqrt

PARAMS = {'x0': 2}                              # the point of the line with this x
ANSWER = '1'
VARIANTS = [{'x0': -1}]
_O = ((-1, 6), (1, 4), (2, 3), (-2, 7))         # x² + y² + ey = f


def solve(x0=2):
    y0 = (4 * x0 - 11) / 3
    k = y0 + 3 * x0 / 4
    return ', '.join(str(i) for i, (e, f) in enumerate(_O, 1) if abs(e + 2 * k) < 1e-9 and abs(f + k * k - x0 ** 2 - (y0 - k) ** 2) < 1e-9) or 'ไม่มี'


def check(x0=2):
    y0 = (4 * x0 - 11) / 3
    return ', '.join(str(i) for i, (e, f) in enumerate(_O, 1) if abs(x0 ** 2 + y0 ** 2 + e * y0 - f) < 1e-9
                     and abs(abs(3 * -e / 2 + 11) / 5 - sqrt(f + e * e / 4)) < 1e-9) or 'ไม่มี'
