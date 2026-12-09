"""ข้อ 15 — the route is 3 + 1.5 + 8 + 4.5 = 17 cm = 8.5 km each way: 17 km at 60 km/h is 17 minutes, plus 60 minutes of stops: 77.

The answer is the minutes. Map lengths are in millimetres. ``check`` walks the legs."""

from fractions import Fraction

PARAMS = {'legs': (30, 15, 80, 45), 'scale_m': 500, 'speed': 60, 'stops': (30, 30)}
ANSWER = 77
VARIANTS = [{'speed': 30}, {'stops': (20, 30)}, {'legs': (30, 15, 80, 65)}]


def solve(legs=(30, 15, 80, 45), scale_m=500, speed=60, stops=(30, 30)):
    km = Fraction(2 * sum(legs), 10) * scale_m / 1000
    v = km * 60 / speed + sum(stops)
    return int(v) if v.denominator == 1 else float(v)


def check(legs=(30, 15, 80, 45), scale_m=500, speed=60, stops=(30, 30)):
    t = Fraction(0)
    for leg in list(legs) + list(legs)[::-1]:
        t += Fraction(leg, 10) * scale_m / 1000 / speed * 60
    v = t + sum(stops)
    return int(v) if v.denominator == 1 else float(v)
