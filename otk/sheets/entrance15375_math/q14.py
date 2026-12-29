"""ข้อ 14 — A is x ≤ (3 − √5)/2 or x ≥ (3 + √5)/2 and B = [3/2, 7/2], so [a, b] = [(3 + √5)/2, 7/2] and a + b = 5 + √5/2.

``check`` finds the ends of the overlap by halving intervals."""
from math import sqrt

PARAMS = {'p': 3, 'w': 2}
ANSWER = 6.118033988749895
VARIANTS = [{'w': 1}, {'p': 4, 'w': 3}]


def solve(p=3, w=2):
    s = sqrt(p * p - 4)
    lo, hi = (5 - w) / 2, (5 + w) / 2
    assert (p - s) / 2 < lo < (p + s) / 2 < hi
    return (p + s) / 2 + hi


def check(p=3, w=2):
    def fits(x):
        return x * x - p * x + 1 >= 0 and abs(2 * x - 5) <= w
    inside = max(x / 100 for x in range(1000) if fits(x / 100)) - 0.001
    ends = []
    for out in ((5 - w) / 2 - 0.01, 20.0):
        inn = inside
        for _ in range(100):
            mid = (out + inn) / 2
            out, inn = (out, mid) if fits(mid) else (mid, inn)
        ends.append(inn)
    return sum(ends)
