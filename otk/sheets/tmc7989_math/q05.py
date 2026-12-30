"""ข้อ 5 — The areas are 70 · 22/7 = 220 and 219.8, the volumes 245 · 22/7 = 770 and 769.3.

``check`` calculates in hundredths; h is the height."""
from fractions import Fraction

PARAMS = {'h': 5}
ANSWER = (Fraction(1, 5), Fraction(7, 10))
VARIANTS = [{'h': 10}]


def solve(h=5):
    gap = Fraction(22, 7) - Fraction(314, 100)
    return (2 * 7 * h * gap, 49 * h * gap)


def check(h=5):
    area1, area2 = 2 * 22 * h * 100, 2 * 314 * 7 * h
    volume1, volume2 = 22 * 7 * h * 100, 314 * 49 * h
    return (Fraction(area1 - area2, 100), Fraction(volume1 - volume2, 100))

