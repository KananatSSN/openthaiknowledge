"""ข้อ 152 — With A as origin F = m(2C + B)/3 = C + n(B/2 − C): m = 3/4, n = 1/2, sum 5/4.

``check`` intersects the lines in coordinates; e is the fraction CE/CB."""
from fractions import Fraction

PARAMS = {'e': 1 / 3}
ANSWER = 5 / 4
VARIANTS = [{'e': 1 / 2}]


def solve(e=1 / 3):
    # m(1 − e) = 1 − n and m·e = n/2
    m = 1 / (1 + e)
    return m + 2 * m * e


def check(e=1 / 3):
    e = Fraction(e).limit_denominator(100)
    B, C = (Fraction(3), Fraction(5)), (Fraction(7), Fraction(1))
    D = [v / 2 for v in B]
    E = [C[i] + e * (B[i] - C[i]) for i in (0, 1)]
    V = [C[i] - D[i] for i in (0, 1)]
    # m·E = C − n·V
    det = E[0] * V[1] - E[1] * V[0]
    m, n = (C[0] * V[1] - C[1] * V[0]) / det, (E[0] * C[1] - E[1] * C[0]) / det
    return float(m + n)
