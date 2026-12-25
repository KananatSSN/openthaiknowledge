"""ข้อ 7 — AF = ½AB + ¼AC, so |AF × AB| is a quarter of |AB × AC|: 8.

``p`` : ``q`` is BE : EC and ``v`` the 2. ``check`` finds F with coordinates."""
from fractions import Fraction

PARAMS = {'p': 1, 'q': 2, 'v': 2}
ANSWER = 8
VARIANTS = [{'p': 1, 'q': 1}, {'p': 3, 'q': 2, 'v': 5}, {'q': 5}]


def solve(p, q, v):
    return Fraction(v * (q + 2 * p), p)


def check(p, q, v):
    B, C = (Fraction(4), Fraction(1)), (Fraction(2), Fraction(7))      # A = (0, 0)
    cross = lambda s, t: s[0] * t[1] - s[1] * t[0]
    E = tuple((q * b + p * c) / (p + q) for b, c in zip(B, C))
    D = tuple(c / 2 for c in C)
    BD = (D[0] - B[0], D[1] - B[1])
    t = cross(B, BD) / cross(E, BD)                       # t·E − B is along BD
    F = (t * E[0], t * E[1])
    return v * abs(cross(B, C)) / abs(cross(F, B))
