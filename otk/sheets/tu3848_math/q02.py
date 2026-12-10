"""ข้อ 2 — the legs 13 and 15 with the base difference 14 form a 13-14-15 triangle of height 12: (30 + 44)/2 × 12 = 444.

The answer is the area. ``check`` places the trapezoid in coordinates."""

from fractions import Fraction

PARAMS = {'ab': 13, 'bc': 44, 'cd': 15, 'da': 30}
ANSWER = 444
VARIANTS = [{'bc': 54, 'da': 40}, {'ab': 10, 'cd': 17, 'bc': 31, 'da': 10}, {'ab': 20, 'cd': 13, 'bc': 41, 'da': 20}]
TOL = 1e-6


def solve(ab=13, bc=44, cd=15, da=30):
    d = bc - da
    s = Fraction(ab + cd + d, 2)
    k2 = s * (s - ab) * (s - cd) * (s - d)
    # height = 2K/d, area = (bc + da)/2 * height, so area^2 = (bc + da)^2 K^2 / d^2
    a2 = Fraction((bc + da) ** 2, d * d) * k2
    import math
    r = math.isqrt(a2.numerator) if a2.denominator == 1 else None
    if r is not None and r * r == a2.numerator:
        return r
    return math.sqrt(float(a2))


def check(ab=13, bc=44, cd=15, da=30):
    import math
    d = bc - da
    x = (ab * ab - cd * cd + d * d) / (2 * d)
    h = math.sqrt(ab * ab - x * x)
    P = [(0.0, 0.0), (float(bc), 0.0), (x + da, h), (x, h)]
    v = abs(sum(p[0] * q[1] - q[0] * p[1] for p, q in zip(P, P[1:] + P[:1]))) / 2
    return int(round(v)) if abs(v - round(v)) < 1e-6 else v
