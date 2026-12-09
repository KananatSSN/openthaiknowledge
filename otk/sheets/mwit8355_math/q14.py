"""ข้อ 14 — square of side 40 with the quarter circle about A from D to B; F on the arc with EF ⊥ AD and (AE − EF) : EF = 1 : 3 gives EF = 24,
AE = 32; G on DC with DG : GC = 3 : 1. A₁ (bounded by DG, GF and arc DF) and A₂ (between arc FB and chord FB) differ by
R²π/4 − R(x_F + y_F)/2 − [DGF] = 400π − 1240, so (b − a)/8 = 105.

The answer is (b − a)/8. ``solve`` uses that difference; ``check`` measures A₁ and A₂ with fine polygons for the arcs and finds the whole a
with aπ − (A₂ − A₁) whole.
"""

import math
from fractions import Fraction

PARAMS = {"s": 40, "g": (3, 1), "r": (1, 3)}
ANSWER = 105.0
VARIANTS = [{"s": 20}, {"s": 80}, {"g": (1, 1)}]
TOL = 1e-9


def _F(s, r):
    k = Fraction(r[0] + r[1], r[1])               # AE = k·EF
    ef2 = Fraction(s * s) / (1 + k * k)
    ef = Fraction(math.isqrt(ef2.numerator), math.isqrt(ef2.denominator))
    return ef, k * ef


def solve(s=40, g=(3, 1), r=(1, 3)):
    xf, yf = _F(s, r)
    dg = Fraction(s * g[0], g[0] + g[1])
    a = Fraction(s * s, 4)
    b = Fraction(s, 2) * (xf + yf) + dg * (s - yf) / 2
    return float((b - a) / 8)


def check(s=40, g=(3, 1), r=(1, 3)):
    xf, yf = (float(v) for v in _F(s, r))
    dg = s * g[0] / (g[0] + g[1])
    tf = math.atan2(yf, xf)
    n = 200000

    def arc(t0, t1):
        return [(s * math.cos(t0 + (t1 - t0) * i / n), s * math.sin(t0 + (t1 - t0) * i / n)) for i in range(n + 1)]

    def area(P):
        return abs(sum(P[i][0] * P[(i + 1) % len(P)][1] - P[(i + 1) % len(P)][0] * P[i][1] for i in range(len(P)))) / 2

    A1 = area([(0.0, float(s)), (dg, float(s))] + arc(tf, math.pi / 2)[::1])
    A2 = area(arc(0.0, tf))
    V = A2 - A1
    for a in range(0, 4 * s * s):
        b = a * math.pi - V
        if abs(b - round(b)) < 1e-6:
            return (round(b) - a) / 8
    return None
