"""ข้อ 1.13 — a horse eats 700 ÷ 35 = 20 kg a day, so 37 horses take 13,320 ÷ 740 = 18 days.

The answer is the days. ``check`` feeds day by day."""

from fractions import Fraction

PARAMS = {'h': 5, 'd': 7, 'kg': 700, 'h2': 37, 'kg2': 13320}
ANSWER = 18
VARIANTS = [{'kg2': 11100}, {'h2': 30, 'kg2': 6000}, {'kg': 1050, 'kg2': 19980}]


def solve(h=5, d=7, kg=700, h2=37, kg2=13320):
    per = Fraction(kg, h * d)
    v = kg2 / (h2 * per)
    return int(v) if v.denominator == 1 else float(v)


def check(h=5, d=7, kg=700, h2=37, kg2=13320):
    per = kg / (h * d)
    left, days = kg2, 0
    while left > 1e-9:
        left -= h2 * per
        days += 1
    return days
