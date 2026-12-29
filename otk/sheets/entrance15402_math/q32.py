"""ข้อ 32 — (O + A + B)/3 = (0, 4).

``check`` lets two medians meet."""
from fractions import Fraction as F

PARAMS = {'h': 6}                               # A(1300, h), B(−1300, h)
ANSWER = '1'
VARIANTS = [{'h': 4.5}]


def solve(h=6):
    return {4: '1', 3: '3'}.get(2 * h / 3, '5')


def check(h=6):
    # the median from O runs up the Y axis; the one from A(1300, h) goes to the midpoint (−650, h/2) of OB
    m = (F(h) - F(h) / 2) / F(1300 + 650)
    y = F(h) - 1300 * m
    return ', '.join(str(i) for i, o in enumerate(((0, 4), (3, 0), (0, 3), (4, 0)), 1) if o == (0, y)) or '5'
