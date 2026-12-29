"""ข้อ 28 — The last class has 0.25, so 0.75 lies below 60 g; less 0.40 below 40 g leaves 0.35.

``check`` fills in the table."""
from fractions import Fraction as F

PARAMS = {'cumulative': (25, 40, 70), 'last': 25}
ANSWER = 0.35
VARIANTS = [{'last': 10}, {'cumulative': (20, 35, 60)}, {'cumulative': (5, 30, 55), 'last': 20}]


def solve(cumulative=(25, 40, 70), last=25):
    return F(100 - last - cumulative[1], 100)


def check(cumulative=(25, 40, 70), last=25):
    a, b, c = cumulative
    share = [a, b - a, c - b]
    share += [100 - last - sum(share), last]
    assert sum(share) == 100 and min(share) >= 0
    return F(share[2] + share[3], 100)
