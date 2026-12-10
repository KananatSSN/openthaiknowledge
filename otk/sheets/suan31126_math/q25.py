"""ข้อ 25 — the perimeter makes BC = 15, so BE = CF = 3; AECF is 270 − ½ × 18 × 3 − ½ × 15 × 15 = 130.5.

The answer is the area. ``check`` uses the shoelace formula."""

from fractions import Fraction

PARAMS = {'perim': 66, 'ab': 18, 'ce': 12}
ANSWER = 130.5
VARIANTS = [{'ce': 10}, {'perim': 70}, {'ab': 20, 'perim': 70, 'ce': 9}]
TOL = 1e-9


def solve(perim=66, ab=18, ce=12):
    bc = Fraction(perim, 2) - ab
    be = bc - ce
    v = ab * bc - Fraction(ab * be, 2) - bc * (ab - be) / 2
    return float(v)


def check(perim=66, ab=18, ce=12):
    bc = perim / 2 - ab
    be = bc - ce
    A, C = (0.0, 0.0), (ab, bc)
    E = (ab, be)
    Fp = (ab - be, bc)
    P = [A, E, C, Fp]
    return abs(sum(p[0] * q[1] - q[0] * p[1] for p, q in zip(P, P[1:] + P[:1]))) / 2
