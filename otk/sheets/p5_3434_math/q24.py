"""ข้อ 24 — the pair averages 53, 46 and 48 add to (2A + 2B + 2C)/2 = A + B + C = 147, so the average of the three is 49 (option 2).

The answer is (ab + bc + ac) / 3. ``check`` finds A, B and C themselves."""

from fractions import Fraction

PARAMS = {'ab': 53, 'bc': 46, 'ac': 48}
ANSWER = 49
VARIANTS = [{'ab': 56}, {'bc': 40}, {'ab': 30, 'bc': 24, 'ac': 33}]


def solve(ab=53, bc=46, ac=48):
    v = Fraction(ab + bc + ac, 3)
    return int(v) if v.denominator == 1 else float(v)


def check(ab=53, bc=46, ac=48):
    s = ab + bc + ac
    A, B, C = s - 2 * bc, s - 2 * ac, s - 2 * ab
    assert A + B == 2 * ab and B + C == 2 * bc
    v = Fraction(A + B + C, 3)
    return int(v) if v.denominator == 1 else float(v)
