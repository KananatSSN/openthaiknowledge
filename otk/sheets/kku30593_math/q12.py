"""ข้อ 12 — AE = 6, EB = 3, DB = 2, BC = 6 with D-E-F straight: Menelaus (AE/EB)(BD/DC)(CF/FA) = 1 gives 2 · (2/8) · CF/FA = 1,
so AF : FC = 1 : 2.

The answer is AF/FC as (n, d). ``solve`` uses Menelaus; ``check`` builds the figure and intersects the lines."""

import math
from fractions import Fraction

PARAMS = {'ae': 6, 'eb': 3, 'db': 2, 'bc': 6}
ANSWER = (1, 2)
VARIANTS = [{'db': 3}, {'ae': 4, 'eb': 4}, {'bc': 10, 'db': 5}]


def solve(ae=6, eb=3, db=2, bc=6):
    v = Fraction(ae, eb) * Fraction(db, db + bc)
    return (v.numerator, v.denominator)


def check(ae=6, eb=3, db=2, bc=6):
    B = (0.0, 0.0)
    C = (float(bc), 0.0)
    D = (-float(db), 0.0)
    A = (2.0, 7.0)
    E = (A[0] + (B[0] - A[0]) * ae / (ae + eb), A[1] + (B[1] - A[1]) * ae / (ae + eb))
    d1, d2 = (E[0] - D[0], E[1] - D[1]), (C[0] - A[0], C[1] - A[1])
    den = d1[0] * d2[1] - d1[1] * d2[0]
    t = ((A[0] - D[0]) * d2[1] - (A[1] - D[1]) * d2[0]) / den
    Fp = (D[0] + t * d1[0], D[1] + t * d1[1])
    v = Fraction(math.dist(A, Fp) / math.dist(Fp, C)).limit_denominator(1000)
    return (v.numerator, v.denominator)
