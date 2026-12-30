"""ข้อ 12 — The corners are (−a/2, −a/2), (a/2, a/2) and (a/2, −3a/2): a triangle.

``check`` clips a large square by the lines one after another and counts corners; third = False drops condition (3)."""
from fractions import Fraction

PARAMS = {'third': True}
ANSWER = 3
VARIANTS = [{'third': False}]


def solve(third=True):
    # without (3) the region is a parallelogram with diagonal x = y
    return 3 if third else 4


def check(third=True):
    a = 2
    rows = [(1, 1, a), (-1, -1, a), (1, 0, Fraction(a, 2)), (-1, 0, Fraction(a, 2))] + ([(-1, 1, 0)] if third else [])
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
