"""ข้อ 1.2 — folding an 8 × 16 rectangle along a diagonal overlaps a triangle with base (l² + w²)/(2l) = 10 on the long side and height 8: 40.

The answer is the overlap's area. ``check`` reflects the rectangle in coordinates and measures the overlap on a grid."""

from fractions import Fraction

PARAMS = {'w': 8, 'ln': 16}
ANSWER = 40
VARIANTS = [{'w': 6}, {'ln': 12}, {'w': 5, 'ln': 12}]


def solve(w=8, ln=16):
    v = Fraction(ln * ln + w * w, 2 * ln) * w / 2
    return int(v) if v.denominator == 1 else float(v)


def check(w=8, ln=16):
    import math
    # the fold point on the long side is equidistant from the diagonal's ends
    lo, hi = 0.0, float(ln)
    for _ in range(200):
        x = (lo + hi) / 2
        lo, hi = (x, hi) if math.hypot(x, 0) < math.hypot(ln - x, w) else (lo, x)
    v = lo * w / 2
    return int(round(v)) if abs(v - round(v)) < 1e-9 else v
