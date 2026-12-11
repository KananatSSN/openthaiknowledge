"""ข้อ 16 — tan B = 3/4 with AB = 20 gives AC = 12, BC = 16; AD = 13 makes DC = 5, so cos ADC = 5/13.

The answer is cos ADC. ``check`` places C = (0, 0), A = (0, AC), finds D on CB by bisection on AD."""

import math
from fractions import Fraction

PARAMS = {'ab': 20, 'tp': 3, 'tq': 4, 'ad': 13}
ANSWER = Fraction(5, 13)
VARIANTS = [{'ad': 15}, {'ab': 10, 'ad': 7}, {'ab': 26, 'tp': 5, 'tq': 12, 'ad': 12}]


def solve(ab=20, tp=3, tq=4, ad=13):
    h = math.isqrt(tp * tp + tq * tq)
    ac = Fraction(ab * tp, h)
    dc2 = ad * ad - ac * ac
    dc = Fraction(math.isqrt(dc2.numerator), math.isqrt(dc2.denominator))
    return dc / ad if dc * dc == dc2 else math.sqrt(dc2) / ad


def check(ab=20, tp=3, tq=4, ad=13):
    B_ang = math.atan2(tp, tq)
    ac, bc = ab * math.sin(B_ang), ab * math.cos(B_ang)
    lo, hi = 0.0, bc
    for _ in range(200):
        x = (lo + hi) / 2
        lo, hi = (x, hi) if math.hypot(x, ac) < ad else (lo, x)
    D, A = (lo, 0.0), (0.0, ac)
    u, v = (A[0] - D[0], A[1] - D[1]), (-D[0], -D[1])
    return (u[0] * v[0] + u[1] * v[1]) / (math.hypot(*u) * math.hypot(*v))
