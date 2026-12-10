"""ข้อ 37 — multiplying by sin θ cos θ: k cos²θ + 3 sin²θ = 3, so k = 3 and k² = 9.

The answer is k². ``check`` solves for k at several angles."""

from fractions import Fraction

PARAMS = {'c': 3}
ANSWER = 9
VARIANTS = [{'c': 2}, {'c': 5}, {'c': 0.5}]
TOL = 1e-6


def solve(c=3):
    v = Fraction(c).limit_denominator(100) ** 2
    return int(v) if v.denominator == 1 else float(v)


def check(c=3):
    import math
    ks = set()
    for d in (17, 33, 58, 71):
        t = math.radians(d)
        k = (c / (math.sin(t) * math.cos(t)) - c * math.tan(t)) * math.tan(t)
        ks.add(round(k, 9))
    assert len(ks) == 1
    v = ks.pop() ** 2
    return int(round(v)) if abs(v - round(v)) < 1e-6 else v
