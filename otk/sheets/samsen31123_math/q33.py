"""ข้อ 33 — two 6 × 18 rectangles cover 156, so they overlap in 2·108 − 156 = 60.

The answer is the rhombus's area. ``solve`` uses the union; ``check`` uses the figure: the rhombus's long diagonal joins opposite corners
of the horizontal rectangle, so its side s satisfies s² = w² + (ln − s)² and its area is s·w."""

from fractions import Fraction

PARAMS = {'w': 6, 'ln': 18, 'union': 156}
ANSWER = 60
VARIANTS = [{'w': 8, 'ln': 16, 'union': 176}, {'w': 10, 'ln': 20, 'union': 275}, {'w': 12, 'ln': 16, 'union': 234}]


def solve(w=6, ln=18, union=156):
    v = 2 * w * ln - Fraction(union)
    return int(v) if v.denominator == 1 else float(v)


def check(w=6, ln=18, union=156):
    lo, hi = 0.0, float(ln)
    for _ in range(200):
        s = (lo + hi) / 2
        lo, hi = (s, hi) if s * s < w * w + (ln - s) ** 2 else (lo, s)
    v = lo * w
    return int(round(v)) if abs(v - round(v)) < 1e-6 else v
