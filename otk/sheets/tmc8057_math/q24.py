"""ข้อ 24 — The corners are (a/2, a/2), (−a/2, −a/2) and (3a/2, −a/2): a triangle.

``check`` clips a large square by the lines and counts corners; second = False drops condition 2."""
from fractions import Fraction

PARAMS = {'second': True}
ANSWER = 3
VARIANTS = [{'second': False}]


def solve(second=True):
    # without y ≤ x the region is a parallelogram
    return 3 if second else 4


def check(second=True):
    a = 2
    rows = [(1, 1, a), (-1, -1, a), (0, 1, Fraction(a, 2)), (0, -1, Fraction(a, 2))] + ([(-1, 1, 0)] if second else [])
    poly = [(-50, -50), (50, -50), (50, 50), (-50, 50)]
    for p, q, r in rows:                                   # px + qy ≤ r
        new = []
        for (x1, y1), (x2, y2) in zip(poly, poly[1:] + poly[:1]):
            d1, d2 = r - p * x1 - q * y1, r - p * x2 - q * y2
            if d1 >= 0:
                new.append((x1, y1))
            if d1 * d2 < 0:
                t = Fraction(d1) / (d1 - d2)
                new.append((x1 + t * (x2 - x1), y1 + t * (y2 - y1)))
        poly = [v for k, v in enumerate(new) if v != new[k - 1]]
    return len(poly)
