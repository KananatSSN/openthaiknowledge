"""ข้อ 20 — the slope gives b − a = 7, the midpoint has y = 2 and so x = 1/2; the radius squared is (7² + 6²)/4.

``check`` tries a and b in halves and measures AB."""
from fractions import Fraction as F

PARAMS = {'run': 7, 'rise': 6, 'm': 4}
ANSWER = '1/2, 2, 85/4'
VARIANTS = [{'run': 9}, {'m': 2}]


def solve(run=7, rise=6, m=4):
    return f'{F(2, m)}, 2, {F(run * run + rise * rise, 4)}'


def check(run=7, rise=6, m=4):
    top, low = 2 + F(rise, 2), 2 - F(rise, 2)
    for i in range(-60, 61):
        for j in range(-60, 61):
            a, b = F(i, 2), F(j, 2)
            if b != a and (low - top) / (b - a) == F(-rise, run) and (top + low) / 2 == m * (a + b) / 2:
                x = (a + b) / 2
                return f'{x}, {m * x}, {(a - x) ** 2 + (top - m * x) ** 2}'
