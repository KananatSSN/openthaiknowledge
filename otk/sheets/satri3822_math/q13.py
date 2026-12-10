"""ข้อ 13 — the lower half holds x and 144°, so x = 36 and water (3x) is 108°; waste is 72°. Electricity and waste together are 216° of
240 pupils: 144.

The answer is the pupils. ``check`` works in degrees per pupil."""

from fractions import Fraction

PARAMS = {'n': 240, 'elec': 144, 'k': 3}
ANSWER = 144
VARIANTS = [{'n': 360}, {'elec': 135}, {'k': 2}]


def solve(n=240, elec=144, k=3):
    x = 180 - elec
    waste = 180 - k * x
    v = Fraction(n * (elec + waste), 360)
    return int(v) if v.denominator == 1 else float(v)


def check(n=240, elec=144, k=3):
    for x in range(1, 180):
        if x + elec == 180:
            water = k * x
            waste = 180 - water
            v = (elec + waste) / 360 * n
            return int(round(v)) if abs(v - round(v)) < 1e-9 else v
    return None
