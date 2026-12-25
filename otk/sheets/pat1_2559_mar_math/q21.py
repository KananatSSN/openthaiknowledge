"""ข้อ 21 — 700 − 6Σx + 90 = 310 gives Σx = 80, mean 8, variance 70 − 64 = 6; multiplying by 3 makes it 54.

The new data are kxᵢ − 1. ``check`` builds data with the two given sums and measures the variance."""
import math
from fractions import Fraction

PARAMS = {'sq_mean': 70, 'c': 3, 'dev': 310, 'k': 3}
ANSWER = 54
VARIANTS = [{'dev': 330}, {'k': -2}, {'sq_mean': 50, 'c': 2, 'dev': 300, 'k': 4}]


def solve(sq_mean, c, dev, k):
    mean = Fraction(10 * sq_mean + 10 * c * c - dev, 20 * c)
    return k * k * (sq_mean - mean * mean)


def check(sq_mean, c, dev, k):
    lo, hi = 0.0, math.sqrt(sq_mean)                     # mean m, spread s = √(sq_mean − m²)
    data = lambda m: [m + s * math.sqrt(sq_mean - m * m) for s in (1, -1)] * 5
    for _ in range(100):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if sum((x - c) ** 2 for x in data(m)) > dev else (lo, m)
    new = [k * x - 1 for x in data(lo)]
    avg = sum(new) / 10
    return sum((x - avg) ** 2 for x in new) / 10
