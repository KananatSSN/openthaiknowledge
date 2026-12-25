"""ข้อ 13 — with A = (0, 0): B = (6, −3), C = (8, 0), P = (4, 0), Q = (2, −1), so PQ⃗ = −2i⃗ − j⃗.

``split`` is AQ : QB. ``check`` finds Q by trial along AB."""
from fractions import Fraction

PARAMS = {'AB': (6, -3), 'BC': (2, 3), 'split': (1, 2)}
ANSWER = (-2, -1)
VARIANTS = [{'split': (2, 1)}, {'BC': (4, 1)}, {'AB': (4, 8), 'split': (3, 1)}]


def solve(AB, BC, split):
    t = Fraction(split[0], sum(split))
    return tuple(t * u - Fraction(u + v, 2) for u, v in zip(AB, BC))


def check(AB, BC, split):
    B = AB
    C = (AB[0] + BC[0], AB[1] + BC[1])
    P = next((Fraction(x, 2), Fraction(y, 2)) for x in range(-60, 61) for y in range(-60, 61)
             if x == C[0] and y == C[1])                 # as far from A as from C
    for k in range(1, 120):
        Q = (Fraction(k, 120) * B[0], Fraction(k, 120) * B[1])
        if split[1] * Q[0] == split[0] * (B[0] - Q[0]) and split[1] * Q[1] == split[0] * (B[1] - Q[1]):
            return Q[0] - P[0], Q[1] - P[1]
    return None
