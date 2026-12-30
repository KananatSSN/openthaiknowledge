"""ข้อ 18 — The base is 5 cm and S = 75/8.

``check`` adds thin strips; h is the height 15/4 in quarters."""
from fractions import Fraction

PARAMS = {'h': 15}
ANSWER = 150
VARIANTS = [{'h': 12}]


def solve(h=15):
    x = Fraction(h, 4)
    return 16 * x * x * Fraction(4, 3) / 2


def check(h=15):
    x, n = h / 4, 2000
    area = sum(4 * x / 3 * (k + 0.5) / n * x / n for k in range(n))
    return round(16 * area, 6)

