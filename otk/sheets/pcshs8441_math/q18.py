"""ข้อ 18 — the small circle (12π around) has radius 6, so EFGH has side 12; the big circle (64π) has radius 8, so ABCD has side 16.
The strip ABFE is a trapezoid (16 + 12)/2 × 2 = 28.

The answer is the area. ``check`` uses the shoelace formula on the centred squares."""

from fractions import Fraction

PARAMS = {'circ': 12, 'area': 64}
ANSWER = 28
VARIANTS = [{'circ': 10}, {'area': 100}, {'circ': 8, 'area': 36}]


def solve(circ=12, area=64):
    import math
    s, S = circ, 2 * math.isqrt(area)
    v = Fraction(S + s, 2) * Fraction(S - s, 2)
    return int(v) if v.denominator == 1 else float(v)


def check(circ=12, area=64):
    import math
    s = 2 * (circ / 2)
    S = 2 * math.sqrt(area)
    A, B = (-S / 2, S / 2), (S / 2, S / 2)
    E, Fp = (-s / 2, s / 2), (s / 2, s / 2)
    P = [A, B, Fp, E]
    v = abs(sum(p[0] * q[1] - q[0] * p[1] for p, q in zip(P, P[1:] + P[:1]))) / 2
    return int(round(v)) if abs(v - round(v)) < 1e-9 else v
