"""ข้อ 19 — The second sum is least at the mean, so the mean is 11 and 45 = 9s² + 9 · 1²: s² = 4.

``check`` builds data with mean 11 and the first sum as given; total is that sum."""
from statistics import pvariance

PARAMS = {'total': 45}
ANSWER = 4
VARIANTS = [{'total': 27}]


def solve(total=45):
    return total / 9 - 1


def check(total=45):
    # 11 ± d four times each and one 11: scale d by bisection
    lo, hi = 0.0, 50.0
    for _ in range(200):
        d = (lo + hi) / 2
        data = [11 + d] * 4 + [11 - d] * 4 + [11]
        lo, hi = (d, hi) if sum((x - 10) ** 2 for x in data) < total else (lo, d)
    data = [11 + lo] * 4 + [11 - lo] * 4 + [11]
    assert min(range(0, 23), key=lambda m: sum((x - m) ** 2 for x in data)) == 11
    return round(pvariance(data), 9)
