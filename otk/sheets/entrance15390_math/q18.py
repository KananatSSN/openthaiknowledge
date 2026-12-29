"""ข้อ 18 — 1: both are 1 or both −1; 2: (cos² θ − sin² θ) · 1. 3 has the period 2/3, and 4 leaves out −π/2.

As printed both 1 and 2 are true; the printed key has only 1. ``check`` tests many angles."""
from math import asin, cos, pi, sin

PARAMS = {'period': (1, 3)}
ANSWER = '1, 2'
VARIANTS = [{'period': (2, 3)}]


def solve(period=(1, 3)):
    return '1, 2, 3' if period == (2, 3) else '1, 2'


def check(period=(1, 3)):
    d = [k * pi / 12 for k in range(-24, 25)]
    one = all(abs(sin(a) - cos(b)) < 1e-9 for a in d for b in d if abs(sin(a) * cos(b) - 1) < 1e-9)
    two = all(abs(cos(t) ** 4 - sin(t) ** 4 - 1 + 2 * sin(t) ** 2) < 1e-9 for t in d)
    p = period[0] / period[1]
    three = all(abs(sin(3 * pi * (x + p)) - sin(3 * pi * x)) < 1e-9 for x in (0.05, 0.2, 0.31))
    four = [k for k in range(-90, 91) if abs(asin(cos(k * pi / 180))) < 1e-9] == [90]
    return ', '.join(str(i) for i, t in enumerate((one, two, three, four), 1) if t)
