"""ข้อ 2.10 — recasting the volume: 0.09 × 0.81 × 0.005 ÷ 0.003³ = 13500 cubes.

The answer is the cubes. Lengths are in thousandths of a foot. The bar is read as recast (whole cubes cut from it would be 8100).
``check`` divides exact volumes."""

from fractions import Fraction

PARAMS = {'dims': (90, 810, 5), 's': 3}
ANSWER = 13500
VARIANTS = [{'s': 9}, {'dims': (90, 810, 9)}, {'dims': (30, 270, 5)}]
NOTE = "'แบ่งเหล็ก' is read as dividing the volume (recasting)."


def solve(dims=(90, 810, 5), s=3):
    w, ln, h = dims
    v = Fraction(w * ln * h, s ** 3)
    return int(v) if v.denominator == 1 else float(v)


def check(dims=(90, 810, 5), s=3):
    w, ln, h = dims
    v = (w / 1000) * (ln / 1000) * (h / 1000) / (s / 1000) ** 3
    return int(round(v)) if abs(v - round(v)) < 1e-6 else v
