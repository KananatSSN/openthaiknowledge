"""ข้อ 29 — ∠ABC = 45° makes AC = AB = 6 and ABC = 18, so ADE = 72; EF = 14 − 6 = 8 and AE = 20 − 8 = 12, so AD = 12 and
DEF = ½ · 8 · 12 = 48.

The answer is the area of DEF. ``check`` places the points and uses the shoelace formula."""

from fractions import Fraction

PARAMS = {'ab': 6, 'af': 20, 'sum': 14, 'k': 4}
ANSWER = 48
VARIANTS = [{'k': 3}, {'af': 24}, {'ab': 4, 'af': 24, 'sum': 12}]


def solve(ab=6, af=20, sum=14, k=4):
    ac = ab
    ef = sum - ac
    ae = af - ef
    ad = Fraction(2 * k * Fraction(ab * ac, 2), ae)
    v = Fraction(ef) * ad / 2
    return int(v) if v.denominator == 1 else float(v)


def check(ab=6, af=20, sum=14, k=4):
    A, B = (0, 0), (0, -ab)
    C = (ab, 0)                                       # ∠ABC = 45°
    area = lambda P, Q, R: abs(P[0] * (Q[1] - R[1]) + Q[0] * (R[1] - P[1]) + R[0] * (P[1] - Q[1])) / 2
    Fp = (af, 0)
    E = (af - (sum - C[0]), 0)
    for d4 in range(1, 4000):
        D = (0, -Fraction(d4, 4))
        if area(A, D, E) == k * area(A, B, C):
            v = area(D, E, Fp)
            return int(v) if v == int(v) else float(v)
    return None
