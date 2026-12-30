"""ข้อ 118 — With A as origin 3B/5 = (2C + D)/3, so BD = (4D − 10C)/9 and D = (5/2)C + (9/4)BD: m − n = 1/4.

``check`` solves for m and n in coordinates; e is the fraction AE/AB."""
from fractions import Fraction

PARAMS = {'e': 3 / 5}
ANSWER = 1 / 4
VARIANTS = [{'e': 3 / 4}]


def solve(e=3 / 5):
    # B = (2C + D)/(3e): D = mC + n(D − B) gives n(1 − 1/(3e)) = 1 and m = 2n/(3e)
    n = 1 / (1 - 1 / (3 * e))
    return 2 * n / (3 * e) - n


def check(e=3 / 5):
    e = Fraction(e).limit_denominator(100)
    C, D = (Fraction(2), Fraction(1)), (Fraction(4), Fraction(-2))
    E = [C[i] + (D[i] - C[i]) / 3 for i in (0, 1)]
    B = [E[i] / e for i in (0, 1)]
    V = [D[i] - B[i] for i in (0, 1)]
    det = C[0] * V[1] - C[1] * V[0]
    m, n = (D[0] * V[1] - D[1] * V[0]) / det, (C[0] * D[1] - C[1] * D[0]) / det
    return float(m - n)
