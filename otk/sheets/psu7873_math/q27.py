"""ข้อ 27 — each circle sits in a 120° corner, its centre 2r/√3 from the vertex; the centres form a hexagon of side 4 − 2r/√3 = 2r, so
r = 3 − √3 and a² + b² = 18.

The answer is a² + b². ``s`` is the hexagon's side. ``solve`` uses r = s(3 − √3)/4; ``check`` bisects r in coordinates and reads
a and b."""

from fractions import Fraction

PARAMS = {'s': 4}
ANSWER = 18
VARIANTS = [{'s': 8}, {'s': 12}, {'s': 16}]


def solve(s=4):
    a = Fraction(3 * s, 4)
    b = Fraction(3 * s * s, 16)
    assert a.denominator == 1 and b.denominator == 1
    return int(a * a + b * b)


def check(s=4):
    import math
    V0 = (float(s), 0.0)
    V1 = (s / 2, s * math.sqrt(3) / 2)
    lo, hi = 0.0, float(s)
    for _ in range(200):
        r = (lo + hi) / 2
        d = r / math.sin(math.radians(60))
        c0 = (V0[0] - d, 0.0)
        c1 = (V1[0] * (1 - d / s), V1[1] * (1 - d / s))
        lo, hi = (r, hi) if math.dist(c0, c1) > 2 * r else (lo, r)
    for a in range(1, 100):
        b = round((a - lo) ** 2)
        if b > 0 and abs(a - math.sqrt(b) - lo) < 1e-9:
            return a * a + b * b
    return None
