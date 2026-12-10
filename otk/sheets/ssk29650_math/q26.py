"""ข้อ 1.26 — the 12 × 6 rectangle (72) less the square PQRS with diagonal 6 (18) and triangle UTP (9): 45 cm².

The answer is the shaded area. ``check`` uses the shoelace formula."""

from fractions import Fraction

PARAMS = {'w': 12, 'h': 6}
ANSWER = 45
VARIANTS = [{'w': 16}, {'h': 8, 'w': 16}, {'w': 20, 'h': 10}]
NOTE = 'Triangle UTP is read with T at (h/2, 0), as the transcript places it.'


def solve(w=12, h=6):
    half = Fraction(w, 2)
    square = half * half / 2
    tri = Fraction(w, 2) * Fraction(h, 2) / 2
    v = w * h - square - tri
    return int(v) if v.denominator == 1 else float(v)


def check(w=12, h=6):
    shoe = lambda P: abs(sum(p[0] * q[1] - q[0] * p[1] for p, q in zip(P, P[1:] + P[:1]))) / 2
    P = (w / 2, h / 2)
    R = (w, h / 2)
    mid = ((P[0] + R[0]) / 2, h / 2)
    d = (R[0] - P[0]) / 2
    sq = shoe([P, (mid[0], h / 2 + d), R, (mid[0], h / 2 - d)])
    U, T = (0.0, h / 2), (h / 2, 0.0)
    tri = shoe([U, P, T])
    return int(round(w * h - sq - tri))
