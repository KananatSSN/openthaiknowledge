"""ข้อ 25 — 4800 cm³ on a 15 × 20 base stands 16 cm deep: the water touches 300 + 70 × 16 = 1420 cm².

The answer is the wetted area. ``check`` adds the faces one by one."""

from fractions import Fraction

PARAMS = {'w': 15, 'ln': 20, 'h': 18, 'water': 4800}
ANSWER = 1420
VARIANTS = [{'water': 3000}, {'w': 20}, {'ln': 30, 'water': 6300}]


def solve(w=15, ln=20, h=18, water=4800):
    d = Fraction(water, w * ln)
    assert d <= h
    v = w * ln + 2 * (w + ln) * d
    return int(v) if v.denominator == 1 else float(v)


def check(w=15, ln=20, h=18, water=4800):
    d = water / (w * ln)
    faces = [w * ln, w * d, w * d, ln * d, ln * d]
    v = sum(faces)
    return int(round(v)) if abs(v - round(v)) < 1e-9 else v
