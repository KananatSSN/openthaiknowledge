"""ข้อ 29 — The new score equals the mean, so Σ(x − x̄)² stays 49·100 and the variance is 4900/50 = 98.

Population variance (divide by N). ``check`` builds data with the stated spread and recomputes."""
import math
from statistics import fmean, pstdev, pvariance

PARAMS = {'n': 49, 's': 10}
ANSWER = 98
VARIANTS = [{'n': 24}, {'s': 6}, {'n': 9, 's': 5}]


def solve(n=49, s=10):
    return n * s * s / (n + 1)


def check(n=49, s=10):
    raw = [math.sin(3 * i) + i % 4 for i in range(n)]
    m, sd = fmean(raw), pstdev(raw)
    data = [60 + s * (x - m) / sd for x in raw]
    return pvariance(data + [fmean(data)])
