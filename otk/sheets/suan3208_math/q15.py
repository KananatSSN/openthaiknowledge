"""ข้อ 15 — three right triangles 4 by 4 (8 each) and two 4 by 8 (16 each): 56.

The answer is the shaded area. Legs are read from the figure as the transcript gives them. ``check`` uses the shoelace formula."""

from fractions import Fraction

PARAMS = {'tris': ((4, 4), (4, 4), (4, 4), (4, 8), (4, 8))}
ANSWER = 56
VARIANTS = [{'tris': ((4, 4), (4, 8))}, {'tris': ((6, 4), (4, 4), (4, 8))}, {'tris': ((3, 4),)}]
NOTE = 'The legs are read from the figure as the transcript describes them.'


def solve(tris=((4, 4), (4, 4), (4, 4), (4, 8), (4, 8))):
    v = sum(Fraction(a * b, 2) for a, b in tris)
    return int(v) if v.denominator == 1 else float(v)


def check(tris=((4, 4), (4, 4), (4, 4), (4, 8), (4, 8))):
    tot = 0.0
    for a, b in tris:
        P = [(0, 0), (a, 0), (0, b)]
        tot += abs(sum(p[0] * q[1] - q[0] * p[1] for p, q in zip(P, P[1:] + P[:1]))) / 2
    return int(round(tot)) if abs(tot - round(tot)) < 1e-9 else tot
