"""ข้อ 121 — s = 0.45 · 40 = 18, so z runs from −0.5 to −0.25: 0.1915 − 0.0987 = 9.28%.

``check`` uses the normal curve with areas rounded to four places; low is the lower mark."""
from math import erf, sqrt

PARAMS = {'low': 31}
ANSWER = 9.28
VARIANTS = [{'low': 26.5}]


def solve(low=31):
    area = {0.25: 0.0987, 0.5: 0.1915, 0.75: 0.2734}
    return round(100 * (area[(40 - low) / 18] - area[0.25]), 6)


def check(low=31):
    def area(z):
        return round(erf(abs(z) / sqrt(2)) / 2, 4)
    s = 0.45 * 40
    return round(100 * (area((low - 40) / s) - area((35.5 - 40) / s)), 6)
