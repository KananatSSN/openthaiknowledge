"""ข้อ 24 — 1 h 39 min at 44 km/h is 72.6 km; a wheel of diameter 84 cm rolls 264 cm a turn: 27500 turns.

The answer is the turns with π = 22/7. ``check`` works in metres."""

from fractions import Fraction

PARAMS = {'speed': 44, 'mins': 99, 'd': 84}
ANSWER = 27500
VARIANTS = [{'mins': 60}, {'d': 70}, {'speed': 66}]


def solve(speed=44, mins=99, d=84):
    dist = Fraction(speed * 100000 * mins, 60)
    v = dist / (Fraction(22, 7) * d)
    return int(v) if v.denominator == 1 else float(v)


def check(speed=44, mins=99, d=84):
    metres = speed * 1000 * mins / 60
    v = metres / (22 / 7 * d / 100)
    return int(round(v)) if abs(v - round(v)) < 1e-6 else v
