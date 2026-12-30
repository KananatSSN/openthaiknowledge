"""ข้อ 21 — A scores 11; two trapezia of 10.5 cm².

``check`` adds the points in rows; m holds the points of each pair of glasses."""
from fractions import Fraction

PARAMS = {'m': {'A': (5, 3, 3), 'B': (0, 2, 0), 'C': (2, 5, 3), 'D': (5, 0, 2)}}
ANSWER = 21
VARIANTS = [{'m': {'A': (5, 3, 3), 'B': (5, 5, 3), 'C': (2, 5, 3), 'D': (5, 0, 2)}}]


def solve(m={'A': (5, 3, 3), 'B': (0, 2, 0), 'C': (2, 5, 3), 'D': (5, 0, 2)}):
    area = {'A': Fraction(9 + 5, 4) * 3, 'B': Fraction(9, 2) * 3, 'C': Fraction(3, 4), 'D': Fraction(9, 2) * 3}
    return 2 * area[max(m, key=lambda k: sum(m[k]))]


def check(m={'A': (5, 3, 3), 'B': (0, 2, 0), 'C': (2, 5, 3), 'D': (5, 0, 2)}):
    names = sorted(m)
    totals = [sum(column) for column in zip(*(zip(*(m[k] for k in names))))]
    best = names[totals.index(max(totals))]
    # twice the lens in cm²: (top + bottom) · height
    top, bottom, high = {'A': (4.5, 2.5, 3), 'B': (4.5, 4.5, 3), 'C': (1.5, 0, 1), 'D': (4.5, 4.5, 3)}[best]
    return (top + bottom) * high

