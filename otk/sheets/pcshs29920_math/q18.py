"""ข้อ 2.8 — the square has side 14; the shaded triangles AEH and DHG are 24.5 each, 49 together, a face of a cube of side 7. Soil
fills 3/4 of the height: 7·7·5.25 = 257.25 per pot, 3087 for 12.

The answer is the volume. ``check`` uses the shoelace formula and finds the cube's side."""

from fractions import Fraction

PARAMS = {'perim': 56, 'pots': 12, 'gap': (1, 4)}
ANSWER = 3087
VARIANTS = [{'pots': 4}, {'gap': (1, 2)}, {'perim': 112, 'pots': 3}]


def solve(perim=56, pots=12, gap=(1, 4)):
    s = Fraction(perim, 4)
    face = 2 * (s / 2) ** 2 / 2
    import math
    e = Fraction(math.isqrt(int(face)))
    assert e * e == face
    v = pots * e * e * e * (1 - Fraction(*gap))
    return int(v) if v.denominator == 1 else float(v)


def check(perim=56, pots=12, gap=(1, 4)):
    s = perim / 4
    A, D = (0.0, s), (0.0, 0.0)
    E, H, G = (s / 2, s), (0.0, s / 2), (s / 2, 0.0)
    area = lambda P, Q, R: abs(P[0] * (Q[1] - R[1]) + Q[0] * (R[1] - P[1]) + R[0] * (P[1] - Q[1])) / 2
    face = area(A, E, H) + area(D, H, G)
    e = next(k for k in range(1, 1000) if k * k == face)
    v = pots * e ** 3 * (gap[1] - gap[0]) / gap[1]
    return int(round(v)) if abs(v - round(v)) < 1e-9 else v
