"""ข้อ 21 — the vertices (±√12, 0) give a² = 12, and b² = 12 − 3.

``check`` takes a point of each option and tests the sum of distances."""
from math import cos, hypot, sin, sqrt

PARAMS = {'c2': 3}
ANSWER = '12, 9'
VARIANTS = [{'c2': 8}, {'c2': 4}]


def solve(c2=3):
    return f'12, {12 - c2}'


def check(c2=3):
    a = next(k / 100 for k in range(1, 2000) if 3 * k * k / 10000 >= 36 - 1e-9)     # crossing on the X axis, y = 0
    a2 = round(a * a)
    c = sqrt(c2)
    for b2 in range(1, a2):
        pts = [(sqrt(a2) * cos(t), sqrt(b2) * sin(t)) for t in (0.4, 1.0, 1.5)]
        if all(abs(hypot(x - c, y) + hypot(x + c, y) - 2 * sqrt(a2)) < 1e-9 for x, y in pts):
            return f'{a2}, {b2}'
