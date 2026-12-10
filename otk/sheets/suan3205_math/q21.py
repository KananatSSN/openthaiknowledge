"""ข้อ 21 — 10 m³ over 10 m² raises the water 1 m.

The answer is the rise. ``check`` fills in centimetre layers."""

from fractions import Fraction

PARAMS = {'base': 10, 'vol': 10}
ANSWER = 1
VARIANTS = [{'vol': 25}, {'base': 4}, {'base': 8, 'vol': 2}]


def solve(base=10, vol=10):
    v = Fraction(vol, base)
    return int(v) if v.denominator == 1 else float(v)


def check(base=10, vol=10):
    h, filled = 0, 0.0
    while filled < vol - 1e-9:
        filled += base / 100
        h += 1
    v = h / 100
    return int(v) if v == int(v) else v
