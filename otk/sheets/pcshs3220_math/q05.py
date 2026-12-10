"""ข้อ 5 — 18° is 5% and 72° is 20%, so bathing is 100 − 5 − 20 − 25 − 10 = 40% = 240 L: the family uses 600 L a day.

The answer is the family's litres (the tutor's 120 is per person). ``check`` works in degrees."""

from fractions import Fraction

PARAMS = {'bath': 240, 'wash_deg': 72, 'garden': 25, 'car': 10, 'other_deg': 18}
ANSWER = 600
VARIANTS = [{'bath': 300}, {'wash_deg': 90}, {'garden': 30, 'other_deg': 36}]
NOTE = "The question asks for the family's use; the tutor's 120 is per person."


def solve(bath=240, wash_deg=72, garden=25, car=10, other_deg=18):
    pct = 100 - Fraction(wash_deg + other_deg, 360) * 100 - garden - car
    v = bath * 100 / pct
    return int(v) if v.denominator == 1 else float(v)


def check(bath=240, wash_deg=72, garden=25, car=10, other_deg=18):
    bath_deg = 360 - wash_deg - other_deg - Fraction(garden * 360, 100) - Fraction(car * 360, 100)
    v = bath * 360 / bath_deg
    return int(v) if v.denominator == 1 else float(v)
