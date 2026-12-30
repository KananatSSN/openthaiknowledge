"""ข้อ 4 — 90 minutes are 1/16 of a day: 2 · 10¹¹/16 = 1.25 · 10¹⁰ cells, so 125 + 10 = 135.

``check`` counts the cells minute by minute; minutes is the 90."""
from fractions import Fraction

PARAMS = {'minutes': 90}
ANSWER = 135
VARIANTS = [{'minutes': 180}]


def solve(minutes=90):
    a, n = Fraction(2 * minutes, 1440), 11
    while a < 1:
        a, n = a * 10, n - 1
    return 100 * a + n


def check(minutes=90):
    cells = Fraction(0)
    for _ in range(minutes):
        cells += Fraction(2 * 10 ** 11, 24 * 60)
    n = len(str(int(cells))) - 1
    return cells / 10 ** (n - 2) + n

