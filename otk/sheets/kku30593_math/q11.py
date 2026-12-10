"""ข้อ 11 — line D-E-F cuts AB at E (AE = 4, EB = 2) and AC at F (AF = 3, FC = 5), and CB extended at D. Menelaus:
(AE/EB)(BD/DC)(CF/FA) = 1 gives BD/DC = 3/10, so BC : BD = 7 : 3.

The answer is BC/BD as a fraction (n, d). ``solve`` uses Menelaus; ``check`` builds the figure and intersects the lines."""

import math
from fractions import Fraction

PARAMS = {'ae': 4, 'eb': 2, 'af': 3, 'fc': 5}
ANSWER = (7, 3)
VARIANTS = [{'fc': 7}, {'ae': 6, 'eb': 2}, {'af': 2, 'fc': 4, 'ae': 5, 'eb': 1}]


def solve(ae=4, eb=2, af=3, fc=5):
    r = Fraction(ae, eb) * Fraction(fc, af)                  # = DC/BD (Menelaus)
    v = r - 1
    return (v.numerator, v.denominator)


def check(ae=4, eb=2, af=3, fc=5):
    A, B, C = (0.0, 0.0), (6.0, 0.0), (1.5, 5.0)
    at = lambda P, Q, t: (P[0] + (Q[0] - P[0]) * t, P[1] + (Q[1] - P[1]) * t)
    E = at(A, B, ae / (ae + eb))
    Fp = at(A, C, af / (af + fc))
    d1, d2 = (E[0] - Fp[0], E[1] - Fp[1]), (B[0] - C[0], B[1] - C[1])
    den = d1[0] * d2[1] - d1[1] * d2[0]
    s = ((C[0] - Fp[0]) * d2[1] - (C[1] - Fp[1]) * d2[0]) / den
    D = (Fp[0] + s * d1[0], Fp[1] + s * d1[1])
    v = Fraction(math.dist(B, C) / math.dist(B, D)).limit_denominator(1000)
    return (v.numerator, v.denominator)
