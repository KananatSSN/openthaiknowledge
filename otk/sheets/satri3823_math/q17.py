"""ข้อ 17 — the tank holds 26 × 35 × 40 = 36400 cm³; ¾ of it, 27.3 L, is still needed.

The answer is the litres. ``check`` fills in centimetre layers."""

from fractions import Fraction

PARAMS = {'dims': (26, 35, 40), 'f': (1, 4)}
ANSWER = 27.3
VARIANTS = [{'f': (1, 2)}, {'dims': (30, 40, 50)}, {'f': (3, 5)}]
TOL = 1e-9


def solve(dims=(26, 35, 40), f=(1, 4)):
    w, ln, h = dims
    return float(Fraction(w * ln * h, 1000) * (1 - Fraction(*f)))


def check(dims=(26, 35, 40), f=(1, 4)):
    w, ln, h = dims
    level = h * f[0] / f[1]
    add = 0.0
    while level < h - 1e-9:
        step = min(1, h - level)
        add += w * ln * step
        level += step
    return round(add / 1000, 9)
