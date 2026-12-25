"""ข้อ 33 — the right half is A⁻¹. Row 1 of A times its first column: 27 − 5x − 6 = 1, so x = 4.

``col`` is the first column of A⁻¹. ``check`` computes that column for whole x."""
from fractions import Fraction

PARAMS = {'col': (9, -5, -2)}
ANSWER = 4
VARIANTS = [{'col': (Fraction(-9, 4), Fraction(5, 4), Fraction(1, 2))}, {'col': (Fraction(3, 2), Fraction(-5, 6), Fraction(-1, 3))},
            {'col': (Fraction(3, 7), Fraction(-5, 21), Fraction(-2, 21))}]


def solve(col):
    return Fraction(1 - 3 * col[0] - 3 * col[2]) / col[1]


def check(col):
    for x in range(-20, 21):
        cof = (0 * 2 - 9 * 1, -(2 * 2 - 9 * 1), 2 * 1 - 0 * 1)
        det = 3 * cof[0] + x * cof[1] + 3 * cof[2]
        if tuple(Fraction(c, det) for c in cof) == tuple(col):
            return x
    return None
