"""ข้อ 9 — With u = √(2y − 5) the roots are (u + 1)/√2 and (u + 3)/√2, so 2u + 4 = 14, u = 5 and y = 15.

``check`` bisects for y and puts it into the options."""
from math import sqrt

PARAMS = {'k': 7}                               # k√2 on the right
ANSWER = '1'
VARIANTS = [{'k': 5}]
_O = ((2, 5, 35), (3, 2, 14), (4, 3, 39), (2, -5, 35), (2, -7, 1))


def solve(k=7):
    u = k - 2
    y = (u * u + 5) / 2
    return ', '.join(str(i) for i, (a, b, c) in enumerate(_O, 1) if a * y + b == c) or 'ไม่มี'


def check(k=7):
    lo, hi = 2.5, 100.0
    for _ in range(100):
        y = (lo + hi) / 2
        r = sqrt(2 * y - 5)
        lo, hi = (y, hi) if sqrt(y - 2 + r) + sqrt(y + 2 + 3 * r) < k * sqrt(2) else (lo, y)
    return ', '.join(str(i) for i, (a, b, c) in enumerate(_O, 1) if abs(a * lo + b - c) < 1e-6) or 'ไม่มี'
