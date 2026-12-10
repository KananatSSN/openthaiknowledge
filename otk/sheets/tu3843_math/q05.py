"""ข้อ 5 — the chords 30 and 16 sit 8 and 15 from the centre (radius 17) on opposite sides: height 23 and area (30 + 16)/2 × 23 = 529.

The answer is the area. The parallel sides are read on opposite sides of the centre, as the figure draws them. ``check`` places the
vertices on the circle."""

from fractions import Fraction

PARAMS = {'d': 34, 'ab': 30, 'cd': 16}
ANSWER = 529
VARIANTS = [{'cd': 30}, {'d': 26, 'ab': 24, 'cd': 10}, {'d': 50, 'ab': 48, 'cd': 14}]
TOL = 1e-6


def solve(d=34, ab=30, cd=16):
    import math
    R = Fraction(d, 2)
    h1, h2 = (R * R - Fraction(ab, 2) ** 2), (R * R - Fraction(cd, 2) ** 2)
    r1, r2 = math.isqrt(int(h1)), math.isqrt(int(h2))
    assert r1 * r1 == h1 and r2 * r2 == h2
    v = Fraction(ab + cd, 2) * (r1 + r2)
    return int(v) if v.denominator == 1 else float(v)


def check(d=34, ab=30, cd=16):
    import math
    R = d / 2
    y1 = math.sqrt(R * R - (ab / 2) ** 2)
    y2 = -math.sqrt(R * R - (cd / 2) ** 2)
    P = [(-ab / 2, y1), (ab / 2, y1), (cd / 2, y2), (-cd / 2, y2)]
    assert all(abs(math.hypot(*p) - R) < 1e-9 for p in P)
    v = abs(sum(p[0] * q[1] - q[0] * p[1] for p, q in zip(P, P[1:] + P[:1]))) / 2
    return int(round(v)) if abs(v - round(v)) < 1e-6 else v
