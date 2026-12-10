"""ข้อ 2.5 — the tank holds 25 × 42 × 105 = 110250 cm³; the missing 2/5 is 44.10 litres.

The answer is the litres. ``check`` fills in centimetre layers."""

from fractions import Fraction

PARAMS = {'dims': (25, 42, 105), 'f': (3, 5)}
ANSWER = 44.1
VARIANTS = [{'f': (1, 2)}, {'dims': (30, 40, 100)}, {'f': (4, 5)}]
TOL = 1e-9


def solve(dims=(25, 42, 105), f=(3, 5)):
    w, ln, h = dims
    return float(Fraction(w * ln * h, 1000) * (1 - Fraction(*f)))


def check(dims=(25, 42, 105), f=(3, 5)):
    w, ln, h = dims
    level = h * f[0] / f[1]
    return round(w * ln * (h - level) / 1000, 9)
