"""ข้อ 15 — Foci (±3, 0) and ends (0, ±6): b = 6, c = 3, a² = 45.

``check`` finds where the parabolas meet and measures."""
from math import hypot, sqrt

PARAMS = {'p': 12}                              # y² = p(x + 3) and y² = −p(x − 3)
ANSWER = '4'
VARIANTS = [{'p': 3}]


def solve(p=12):
    b2 = 3 * p
    t = (False, b2 == 9, 4 * (b2 + 9) == 45, b2 == 36)
    return ', '.join(str(i) for i, v in enumerate(t, 1) if v)


def check(p=12):
    b = max(y / 10 for y in range(200) if abs((y / 10) ** 2 - p * 3) < 1e-9)
    a = hypot(3, b)                             # an end of the minor axis is a away from each focus
    t = (abs(6 - 12) < 1e-9, abs(2 * b - 6) < 1e-9, abs(2 * a - sqrt(45)) < 1e-9, abs(a * a - 45) < 1e-9 and abs(b * b - 36) < 1e-9)
    return ', '.join(str(i) for i, v in enumerate(t, 1) if v)
