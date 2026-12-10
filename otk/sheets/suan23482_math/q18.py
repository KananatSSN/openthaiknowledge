"""ข้อ 18 — at 17.40 the hands are 70° apart; drawn out to the rim they split the face (area 144π) into 70° and 290° sectors, which differ
by 220/360 × 144π = 88π.

The answer is the difference divided by π. ``check`` measures the hand angles step by step."""

from fractions import Fraction

PARAMS = {'r': 12, 'h': 17, 'm': 40}
ANSWER = 88
VARIANTS = [{'m': 20}, {'h': 14}, {'r': 6}]
NOTE = 'Read as drawing both hands out to the rim (length equal to the radius).'


def solve(r=12, h=17, m=40):
    a = abs(Fraction(30 * (h % 12)) + Fraction(m, 2) - 6 * m) % 360
    a = min(a, 360 - a)
    v = Fraction(r * r) * (360 - 2 * a) / 360
    return int(v) if v.denominator == 1 else float(v)


def check(r=12, h=17, m=40):
    hour = (h % 12) * 30 + m * 0.5
    minute = m * 6.0
    a = abs(hour - minute) % 360
    a = min(a, 360 - a)
    v = r * r * ((360 - a) - a) / 360
    return int(round(v)) if abs(v - round(v)) < 1e-9 else v
