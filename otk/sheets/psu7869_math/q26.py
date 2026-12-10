"""ข้อ 26 — AB = BC = s, AD = s/5 (DB = 4AD) and BE = s/3 (EC = 2BE): area ADE = ½·(s/5)(s/3) = s²/30 against s²/2, so 15 times.

The answer is the ratio. ``check`` uses coordinates and the shoelace formula."""

from fractions import Fraction

PARAMS = {'db': 4, 'ec': 2}
ANSWER = 15
VARIANTS = [{'db': 1}, {'ec': 3}, {'db': 2, 'ec': 1}]


def solve(db=4, ec=2):
    v = Fraction(1, 2) / (Fraction(1, 2) * Fraction(1, db + 1) * Fraction(1, ec + 1))
    return int(v) if v.denominator == 1 else float(v)


def check(db=4, ec=2):
    s = Fraction(1)
    B, A, C = (0, 0), (0, s), (s, 0)
    D = (0, s - s / (db + 1))
    E = (s / (ec + 1), 0)
    area = lambda P, Q, R: abs(P[0] * (Q[1] - R[1]) + Q[0] * (R[1] - P[1]) + R[0] * (P[1] - Q[1])) / 2
    v = area(A, B, C) / area(A, D, E)
    return int(v) if v.denominator == 1 else float(v)
