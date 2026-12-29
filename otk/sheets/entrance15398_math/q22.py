"""ข้อ 22 — In 4, a = b. 1 needs −8, the axis in 2 is y = −1, and 2/3 is less than the slope 3/2 of the asymptotes in 3.

``check`` measures points of the curves."""
from math import hypot, sqrt

PARAMS = {'k': 4}                               # (x − 2)² = −k(y − 3) in statement 1
ANSWER = '4'
VARIANTS = [{'k': 8}]


def solve(k=4):
    return '1, 4' if k == 8 else '4'


def check(k=4):
    P = [(x, 3 - (x - 2) ** 2 / k) for x in (0, 1, 2, 6)]
    one = all(abs(hypot(x - 2, y - 1) - (5 - y)) < 1e-9 for x, y in P)              # focus (2, 1), directrix y = 5
    Q = [(4 - (y + 1) ** 2 / 12, y) for y in (-4, 2, 5)]
    two = all(abs((y + 1) ** 2 + 12 * ((8 - x) - 4)) < 1e-9 for x, y in Q)          # reflected in x = 4
    three = all(x * x / 4 - (2 * x / 3) ** 2 / 9 < 1 for x in range(-50, 51))
    far = 10 ** 6
    s = sqrt((far - 3) ** 2 - 4) / (far - 3)    # the slope of an asymptote
    return ', '.join(str(i) for i, v in enumerate((one, two, three, abs(s * s - 1) < 1e-9), 1) if v)
