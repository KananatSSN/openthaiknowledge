"""ข้อ 4 — h₁(y), h₂(y) ในก้อนแรกของลำดับ dx dy (0 ≤ y ≤ c/2): c − y ≤ x ≤ c (c = 4).

The answer is ((c, −1), (c, 0)) as (constant, slope) pairs: h₁ = 4 − y, h₂ = 4.
``check`` scans two rows of the region and fits the bounds as lines.
"""

from ._tri import row

PARAMS = {"c": 4.0}
ANSWER = ((4.0, -1.0), (4.0, 0.0))
VARIANTS = [{"c": 2.0}, {"c": 6.0}, {"c": 8.0}]
TOL = 1e-3


def solve(c=4.0):
    return ((c, -1.0), (c, 0.0))


def check(c=4.0):
    y1, y2 = 0.1 * c, 0.4 * c
    (lo1, hi1), (lo2, hi2) = row(c, y1), row(c, y2)

    def line(a, b):
        slope = (b - a) / (y2 - y1)
        return (round(a - slope * y1, 3), round(slope, 3))

    return (line(lo1, lo2), line(hi1, hi2))
