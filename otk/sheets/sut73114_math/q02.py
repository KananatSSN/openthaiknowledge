"""ข้อ 2 — g₁(x), g₂(x) ในลำดับ dy dx: c − x ≤ y ≤ x for c/2 ≤ x ≤ c (c = 4).

The answer is (g₁, g₂) as (constant, slope) pairs: ((c, −1), (0, 1)) = ((4, −1), (0, 1)), i.e.
g₁ = 4 − x, g₂ = x. ``check`` scans two columns of the region and fits the bounds as lines.
"""

from ._tri import column

PARAMS = {"c": 4.0}
ANSWER = ((4.0, -1.0), (0.0, 1.0))
VARIANTS = [{"c": 2.0}, {"c": 6.0}, {"c": 8.0}]
TOL = 1e-3


def solve(c=4.0):
    return ((c, -1.0), (0.0, 1.0))


def check(c=4.0):
    x1, x2 = 0.6 * c, 0.9 * c
    (lo1, hi1), (lo2, hi2) = column(c, x1), column(c, x2)

    def line(a, b):
        slope = (b - a) / (x2 - x1)
        return (round(a - slope * x1, 3), round(slope, 3))

    return (line(lo1, lo2), line(hi1, hi2))
