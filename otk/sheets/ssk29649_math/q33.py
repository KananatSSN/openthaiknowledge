"""ข้อ 1.33 — 144 ÷ (4.5 × 8) = 4 m.

The answer is the depth. ``check`` digs in centimetre layers."""

from fractions import Fraction

PARAMS = {'vol': 144, 'w': (9, 2), 'ln': 8}
ANSWER = 4
VARIANTS = [{'vol': 108}, {'ln': 6, 'vol': 108}, {'w': (5, 1), 'vol': 200}]


def solve(vol=144, w=(9, 2), ln=8):
    v = vol / (Fraction(*w) * ln)
    return int(v) if v.denominator == 1 else float(v)


def check(vol=144, w=(9, 2), ln=8):
    area = w[0] / w[1] * ln
    d, dug = 0, 0.0
    while dug < vol - 1e-9:
        d += 1
        dug += area / 100
    v = d / 100
    return int(round(v)) if abs(v - round(v)) < 1e-9 else v
