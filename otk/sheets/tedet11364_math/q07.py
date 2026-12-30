"""ข้อ 7 — 18 + 12 = 30 edges.

``check`` counts edges from faces with Euler's formula; w is the 120 cm."""
from fractions import Fraction

PARAMS = {'w': 120}
ANSWER = 4
VARIANTS = [{'w': 150}]


def solve(w=120):
    return Fraction(w, 3 * 6 + 2 * 6)


def check(w=120):
    edges = lambda corners, faces: corners + faces - 2
    return Fraction(w, edges(12, 8) + edges(7, 7))

