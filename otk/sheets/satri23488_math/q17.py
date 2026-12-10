"""ข้อ 17 — the 31.4 cm side wraps the circles, so r = 5: 3.14 × 25 × 10 = 785 cm³.

The answer is the volume with π = 3.14. Lengths are in millimetres. ``check`` searches r."""

from fractions import Fraction

PARAMS = {'ln': 314, 'h': 100}
ANSWER = 785
VARIANTS = [{'h': 120}, {'ln': 628}, {'ln': 188.4, 'h': 50}]


def solve(ln=314, h=100):
    r = Fraction(ln) / (2 * Fraction(314, 100)) / 10
    v = Fraction(314, 100) * r * r * Fraction(h, 10)
    return int(v) if v.denominator == 1 else float(v)


def check(ln=314, h=100):
    r = next(k / 10 for k in range(1, 10 ** 4) if abs(2 * 3.14 * k / 10 - ln / 10) < 1e-9)
    v = 3.14 * r * r * h / 10
    return int(round(v)) if abs(v - round(v)) < 1e-6 else round(v, 6)
