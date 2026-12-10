"""ข้อ 4 — the power of E: EC·EB = ED·EA, so 3·5 = ED·7, ED = 15/7 and AD = 7 − 15/7 = 34/7.

The answer is AD. ``solve`` uses the power of a point; ``check`` draws the secants, puts a circle through A, B, C and finds D."""

from fractions import Fraction

PARAMS = {'bc': 2, 'ce': 3, 'ae': 7}
ANSWER = 34 / 7
VARIANTS = [{'bc': 4}, {'ae': 8}, {'bc': 6, 'ce': 2, 'ae': 5}]
TOL = 1e-9


def solve(bc=2, ce=3, ae=7):
    return float(ae - Fraction(ce * (ce + bc), ae))


def check(bc=2, ce=3, ae=7):
    import math
    C, B = (float(ce), 0.0), (float(ce + bc), 0.0)
    t = math.radians(40)
    A = (ae * math.cos(t), ae * math.sin(t))
    # circle through A, B, C: centre on x = (C + B)/2
    cx = (C[0] + B[0]) / 2
    cy = ((A[0] - cx) ** 2 + A[1] ** 2 - (C[0] - cx) ** 2) / (2 * A[1])
    r2 = (C[0] - cx) ** 2 + cy ** 2
    u = (math.cos(t), math.sin(t))
    # |s u − centre|² = r²: s² − 2 s (u·c) + |c|² − r² = 0, roots s = ED and s = EA
    b = u[0] * cx + u[1] * cy
    s1 = b - math.sqrt(b * b - (cx * cx + cy * cy - r2))
    return ae - s1
