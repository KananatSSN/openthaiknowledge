"""ข้อ 16 — the point is (6, 8) and the radius has slope 4/3: y − 8 = −¾(x − 6).

``check`` tests which options meet the circle only at that point."""
from math import sqrt

PARAMS = {'x': 6}
ANSWER = '4'
VARIANTS = [{'x': -6}]
# ax + by = c
_O = ((4, 3, 48), (-3, 4, 14), (4, 3, 54), (3, 4, 50))


def solve(x=6):
    y = sqrt(100 - x * x)
    return ', '.join(str(i) for i, (a, b, c) in enumerate(_O, 1) if abs(a * y - b * x) < 1e-9 and abs(a * x + b * y - c) < 1e-9) or 'ไม่มี'


def check(x=6):
    y = sqrt(100 - x * x)
    out = []
    for i, (a, b, c) in enumerate(_O, 1):
        through = abs(a * x + b * y - c) < 1e-9
        # every other point of the line lies outside
        if through and all((x + b * t) ** 2 + (y - a * t) ** 2 > 100 for t in (-1, -0.01, 0.01, 1)):
            out.append(str(i))
    return ', '.join(out) or 'ไม่มี'
