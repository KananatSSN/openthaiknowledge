"""ข้อ 1.16 — two perpendiculars AB = 30 and CD = 20 on AC with crossing lines AD and BC put F at height AB·CD/(AB + CD) = 12.

The answer is EF. ``check`` intersects the lines in coordinates with AC = 7."""

from fractions import Fraction

PARAMS = {'ab': 30, 'cd': 20}
ANSWER = 12
VARIANTS = [{'ab': 6, 'cd': 3}, {'ab': 10, 'cd': 15}, {'ab': 12, 'cd': 4}]
TOL = 1e-9


def solve(ab=30, cd=20):
    v = Fraction(ab * cd, ab + cd)
    return int(v) if v.denominator == 1 else float(v)


def check(ab=30, cd=20):
    # AD: from (0, 0) to (L, cd); BC: from (0, ab) to (L, 0)
    t = ab / (cd + ab)               # (t L, t cd) on BC: y = ab (1 - x / L)
    v = t * cd
    return int(round(v)) if abs(v - round(v)) < 1e-6 else v
