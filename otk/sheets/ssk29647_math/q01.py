"""ข้อ 1.1 — with Q, R, S on a line and PQR equilateral of side 8: P sits 4 from R horizontally and 4√3 high, so PS² = 11² + 48 = 169,
PS = 13.

The answer is PS. ``check`` uses the cosine rule at R (angle 120°)."""

PARAMS = {'s': 8, 'rs': 7}
ANSWER = 13.0
VARIANTS = [{'rs': 8}, {'s': 5, 'rs': 3}, {'s': 3, 'rs': 5}]
TOL = 1e-9


def solve(s=8, rs=7):
    import math
    return math.hypot(s / 2 + rs, s * math.sqrt(3) / 2)


def check(s=8, rs=7):
    import math
    return math.sqrt(s * s + rs * rs - 2 * s * rs * math.cos(math.radians(120)))
