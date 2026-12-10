"""ข้อ 26 — with BP = 73 = s sin φ and CQ = 47 = s sin(φ + 60°), s cos φ = (2·47 − 73)/√3 = 7√3 and s² = 73² + 147 = 74²: the perimeter
is 222.

The answer is the perimeter. ``check`` finds φ by bisection."""

from fractions import Fraction

PARAMS = {'bp': 73, 'cq': 47}
ANSWER = 222
VARIANTS = [{'cq': 50}, {'bp': 80}, {'bp': 40, 'cq': 30}]
TOL = 1e-6
NOTE = 'B and C lie on the same side of PQ (the line through A misses the triangle).'


def solve(bp=73, cq=47):
    import math
    s2 = Fraction(bp * bp) + Fraction((2 * cq - bp) ** 2, 3)
    r = math.isqrt(s2.numerator) if s2.denominator == 1 else -1
    if r >= 0 and r * r == s2.numerator:
        return 3 * r
    return 3 * math.sqrt(float(s2))


def check(bp=73, cq=47):
    import math
    g = lambda f: math.sin(f + math.pi / 3) / math.sin(f) - cq / bp
    lo, hi = 1e-9, 2 * math.pi / 3 - 1e-9
    for _ in range(200):
        mid = (lo + hi) / 2
        if (g(lo) > 0) == (g(mid) > 0):
            lo = mid
        else:
            hi = mid
    v = 3 * bp / math.sin(lo)
    return int(round(v)) if abs(v - round(v)) < 1e-6 else v
