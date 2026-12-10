"""ข้อ 25 — the tank holds 150 × 150 × 200 cm³ = 4500 L; going from 4/5 to 1/3 uses 7/15 of it: 2100 L.

The answer is litres used. ``check`` measures the water depths."""

from fractions import Fraction

PARAMS = {'w': 150, 'ln': 150, 'h': 200, 'f1': (4, 5), 'f2': (1, 3)}
ANSWER = 2100
VARIANTS = [{'f2': (1, 5)}, {'h': 300}, {'w': 100, 'f1': (2, 3)}]


def solve(w=150, ln=150, h=200, f1=(4, 5), f2=(1, 3)):
    v = Fraction(w * ln * h, 1000) * (Fraction(*f1) - Fraction(*f2))
    return int(v) if v.denominator == 1 else float(v)


def check(w=150, ln=150, h=200, f1=(4, 5), f2=(1, 3)):
    d1 = h * f1[0] / f1[1]
    d2 = h * f2[0] / f2[1]
    v = w * ln * (d1 - d2) / 1000
    return int(round(v)) if abs(v - round(v)) < 1e-9 else v
