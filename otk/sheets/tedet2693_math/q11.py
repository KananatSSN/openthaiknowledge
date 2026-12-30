"""ข้อ 11 — 630 and 450 baht; 5/9 of 180.

``check`` takes Luna's part of every month; m lists the notes and coins of 500, 100, 50, 20 and 10."""
from fractions import Fraction

PARAMS = {'m': ((1, 0, 1, 4, 0), (1, 0, 0, 2, 0), (0, 2, 6, 0, 5), (0, 0, 6, 8, 0), (0, 3, 3, 0, 0))}
ANSWER = 100
VARIANTS = [{'m': ((1, 2, 0, 1, 0), (1, 0, 0, 2, 0), (0, 2, 6, 0, 5), (0, 0, 6, 8, 0), (0, 3, 3, 0, 0))}]


def solve(m=((1, 0, 1, 4, 0), (1, 0, 0, 2, 0), (0, 2, 6, 0, 5), (0, 0, 6, 8, 0), (0, 3, 3, 0, 0))):
    total = [sum(a * b for a, b in zip(x, (500, 100, 50, 20, 10))) for x in m]
    return (max(total) - min(total)) * 5 // 9


def check(m=((1, 0, 1, 4, 0), (1, 0, 0, 2, 0), (0, 2, 6, 0, 5), (0, 0, 6, 8, 0), (0, 3, 3, 0, 0))):
    luna = []
    for a, b, c, d, e in m:
        luna.append(Fraction(5, 9) * (500 * a + 100 * b + 50 * c + 20 * d + 10 * e))
    luna.sort()
    return luna[-1] - luna[0]

