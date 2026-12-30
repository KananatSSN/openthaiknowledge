"""ข้อ 17 — The area is 1020, so AD = 40; in the right triangle ADC the median DE is 29: 40 + 29 + 29 = 98.

``check`` uses coordinates; the sides AB, BC, CA are the parameter."""
from math import hypot, sqrt

PARAMS = {'s': (41, 51, 58)}
ANSWER = 98
VARIANTS = [{'s': (13, 14, 15)}]


def solve(s=(41, 51, 58)):
    c, a, b = s
    h = (a + b + c) / 2
    return 2 * sqrt(h * (h - a) * (h - b) * (h - c)) / a + b


def check(s=(41, 51, 58)):
    c, a, b = s
    x = (c * c + a * a - b * b) / (2 * a)                   # B = (0, 0), C = (a, 0), A = (x, y)
    y = sqrt(c * c - x * x)
    ex, ey = (x + a) / 2, y / 2
    return round(y + hypot(ex - x, ey) + hypot(ex - x, ey - y), 9)
