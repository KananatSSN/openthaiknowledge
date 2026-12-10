"""ข้อ 19 — legs L with AB + DC = 2L; cos A = 0.28 makes the height 0.96L, so the area is 0.96L² = 2400: L = 50, AB = 64 and DC = 36.

The answer is CD. ``check`` builds the trapezoid and bisects on L."""

from fractions import Fraction

PARAMS = {'area': 2400, 'cos': (28, 100)}
ANSWER = 36
VARIANTS = [{'area': 600}, {'area': 2000, 'cos': (6, 10)}, {'area': 960, 'cos': (8, 10)}]
TOL = 1e-6


def solve(area=2400, cos=(28, 100)):
    import math
    c = Fraction(*cos)
    s2 = 1 - c * c
    s = Fraction(math.isqrt(s2.numerator), math.isqrt(s2.denominator))
    assert s * s == s2
    L2 = Fraction(area) / s
    L = Fraction(math.isqrt(L2.numerator), math.isqrt(L2.denominator))
    assert L * L == L2
    v = L - c * L
    return int(v) if v.denominator == 1 else float(v)


def check(area=2400, cos=(28, 100)):
    import math
    c = cos[0] / cos[1]
    s = math.sqrt(1 - c * c)
    def ar(L):
        dc = L - c * L
        ab = L + c * L
        P = [(0.0, 0.0), (ab, 0.0), (ab - c * L, s * L), (c * L, s * L)]
        return abs(sum(p[0] * q[1] - q[0] * p[1] for p, q in zip(P, P[1:] + P[:1]))) / 2, dc
    lo, hi = 0.0, 1e5
    for _ in range(300):
        m = (lo + hi) / 2
        if ar(m)[0] < area:
            lo = m
        else:
            hi = m
    v = ar(lo)[1]
    return int(round(v)) if abs(v - round(v)) < 1e-6 else v
