"""ข้อ 16 — the rectangle (280) less the half circle on AD (½·(22/7)·49 = 77) plus triangle ECF (½·12·9 = 54): 257.

The answer is the shaded area with π = 22/7. ``check`` uses the shoelace formula for the triangle."""

from fractions import Fraction

PARAMS = {'ab': 20, 'bc': 14, 'be': 2, 'cf': 9}
ANSWER = 257
VARIANTS = [{'cf': 12}, {'be': 4}, {'ab': 30, 'bc': 28}]


def solve(ab=20, bc=14, be=2, cf=9):
    v = ab * bc - Fraction(22, 7) * Fraction(bc, 2) ** 2 / 2 + Fraction((bc - be) * cf, 2)
    return int(v) if v.denominator == 1 else float(v)


def check(ab=20, bc=14, be=2, cf=9):
    A, B, C, D = (0, bc), (ab, bc), (ab, 0), (0, 0)
    E, Fp = (ab, bc - be), (ab + cf, 0)
    tri = Fraction(abs(E[0] * (C[1] - Fp[1]) + C[0] * (Fp[1] - E[1]) + Fp[0] * (E[1] - C[1])), 2)
    rect = Fraction(abs(sum(P[0] * Q[1] - Q[0] * P[1] for P, Q in zip((A, B, C, D), (B, C, D, A)))), 2)
    half = Fraction(22, 7) * Fraction(bc * bc, 8)
    v = rect - half + tri
    return int(v) if v.denominator == 1 else float(v)
