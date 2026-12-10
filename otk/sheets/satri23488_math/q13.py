"""ข้อ 13 — with the far point P at the common right end, the upper triangle has the small square's top (10) as base and height 10
(area 50) and the lower one has corners at the large and middle squares' bottom-left corners (area 57): 107.

The answer is the shaded area. The triangles are read from the figure as the transcript describes them. ``check`` uses the shoelace
formula."""

from fractions import Fraction

PARAMS = {'s': (15, 12, 10)}
ANSWER = 107
VARIANTS = [{'s': (16, 12, 10)}, {'s': (15, 12, 8)}, {'s': (20, 15, 10)}]
NOTE = 'The shaded triangles are read from the figure as the transcript describes them.'


def solve(s=(15, 12, 10)):
    L, M, S = s
    up = Fraction(S * S, 2)
    width = L + M + S
    # lower: (0, −L), (L, −M), (width, 0)
    low = Fraction(abs(L * L - (L - M) * width), 2)
    v = up + low
    return int(v) if v.denominator == 1 else float(v)


def check(s=(15, 12, 10)):
    L, M, S = s
    shoe = lambda P: abs(sum(p[0] * q[1] - q[0] * p[1] for p, q in zip(P, P[1:] + P[:1]))) / 2
    P = (L + M + S, 0)
    up = shoe([(0, S), (S, S), P])
    low = shoe([(0, -L), (L, -M), P])
    v = up + low
    return int(round(v)) if abs(v - round(v)) < 1e-9 else v
