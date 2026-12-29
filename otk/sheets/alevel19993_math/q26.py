"""ข้อ 26 — Σ(a − 24)² = Σ(a − 22)² + 11·2², so the variance is 1034/11 − 4 = 90.

The eleven values are the whole data (population variance). ``check`` builds data with these sums."""
import statistics
from fractions import Fraction

PARAMS = {'n': 11, 'mean': 22, 'about': 24, 'total': 1034}
ANSWER = 90
VARIANTS = [{'total': 594}, {'about': 25}, {'n': 5, 'total': 270}]


def solve(n=11, mean=22, about=24, total=1034):
    return Fraction(total, n) - (about - mean) ** 2


def check(n=11, mean=22, about=24, total=1034):
    # all values at the mean but two, moved by ±t: about-sum = n(about − mean)² + 2t²
    t = ((total - n * (about - mean) ** 2) / 2) ** 0.5
    data = [mean] * (n - 2) + [mean - t, mean + t]
    assert abs(sum((x - about) ** 2 for x in data) - total) < 1e-6
    return statistics.pvariance(data)
