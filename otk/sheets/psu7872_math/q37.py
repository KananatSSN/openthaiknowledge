"""ข้อ 37 — AEC = 25 on base 10 means A is 5 above BC; ABE = ½ · 16 · 5 = 40 = ½ · AB · DE, so DE = 4.

The answer is DE. ``check`` places the points and measures E's distance from AB."""

from fractions import Fraction

PARAMS = {'ab': 20, 'be': 16, 'ec': 10, 'aec': 25}
ANSWER = 4
VARIANTS = [{'aec': 30}, {'be': 12}, {'ab': 25}]


def solve(ab=20, be=16, ec=10, aec=25):
    h = Fraction(2 * aec, ec)
    v = Fraction(be) * h / ab
    return int(v) if v.denominator == 1 else float(v)


def check(ab=20, be=16, ec=10, aec=25):
    import math
    h = 2 * aec / ec
    A, B, E = (math.sqrt(ab * ab - h * h), h), (0.0, 0.0), (float(be), 0.0)
    v = abs((A[0] - B[0]) * (E[1] - B[1]) - (A[1] - B[1]) * (E[0] - B[0])) / math.dist(A, B)
    return int(round(v)) if abs(v - round(v)) < 1e-9 else v
