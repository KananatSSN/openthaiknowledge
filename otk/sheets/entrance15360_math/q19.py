"""ข้อ 19 — the lines through (2, 1) at distance 1 from the origin have slopes 0 and 4/3; the tangent's slope 4a must be −3/4.

Slope 0 would need a vertical tangent, which a parabola of this kind does not have. ``check`` measures the distance from
the origin to the normal line for each a."""
from math import hypot

PARAMS = {'d': 1}
ANSWER = -3 / 16
VARIANTS = [{'d': 0.5}, {'d': 1.5}]


def solve(d=1):
    # |1 − 2m| = d√(1 + m²): the negative tangent slope belongs to the greatest m
    a, b, c = 4 - d * d, -4, 1 - d * d
    m = max((-b + s * (b * b - 4 * a * c) ** 0.5) / (2 * a) for s in (1, -1))
    return -1 / (4 * m)


def check(d=1):
    def away(a):                        # the normal at (2, 1): (x − 2) + 4a(y − 1) = 0
        return abs(-2 - 4 * a) / hypot(1, 4 * a)
    lo, hi = -0.5, 0.0                  # distance 0 at a = −1/2 and 2 at a = 0
    for _ in range(100):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if away(mid) < d else (lo, mid)
    return lo
