"""ข้อ 1.7 — B = 1.5A and B = 1.25C give C = 1.2A, and D = (5/3)C = 2A: D ÷ A = 2.

The answer is D ÷ A. ``check`` uses A = 12."""

from fractions import Fraction

PARAMS = {'ba': (3, 2), 'bc': (5, 4), 'dc': (5, 3)}
ANSWER = 2
VARIANTS = [{'dc': (5, 2)}, {'bc': (3, 2)}, {'ba': (2, 1)}]


def solve(ba=(3, 2), bc=(5, 4), dc=(5, 3)):
    v = Fraction(*ba) / Fraction(*bc) * Fraction(*dc)
    return int(v) if v.denominator == 1 else float(v)


def check(ba=(3, 2), bc=(5, 4), dc=(5, 3)):
    A = 12.0
    B = A * ba[0] / ba[1]
    C = B / (bc[0] / bc[1])
    D = C * dc[0] / dc[1]
    v = D / A
    return int(round(v)) if abs(v - round(v)) < 1e-9 else v
