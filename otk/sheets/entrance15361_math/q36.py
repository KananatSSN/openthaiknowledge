"""ข้อ 36 — the total-price index gives a; then average the three prices of 2546 over those of 2545.

``check`` tries every whole a."""
from fractions import Fraction as F

PARAMS = {'base': (2000, 4000), 'mid': (2200, 5000), 'last': (3080, 5400, 6720), 'index': 110}
ANSWER = 120
VARIANTS = [{'last': (2200, 5000, 6600)}, {'index': 105}]


def solve(base=(2000, 4000), mid=(2200, 5000), last=(3080, 5400, 6720), index=110):
    r = F(index, 100)
    a = (sum(mid) - r * sum(base)) / (r - 1)
    return 100 * sum(F(p) / q for p, q in zip(last, (*mid, a))) / 3


def check(base=(2000, 4000), mid=(2200, 5000), last=(3080, 5400, 6720), index=110):
    a = next(a for a in range(1, 10 ** 6) if 100 * (sum(mid) + a) == index * (sum(base) + a))
    return F(100 * (last[0] * mid[1] * a + last[1] * mid[0] * a + last[2] * mid[0] * mid[1]), 3 * mid[0] * mid[1] * a)
