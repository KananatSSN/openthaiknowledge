"""ข้อ 40 — A = 0.25 lies at z = 0.67 + 0.01·14/32 ≈ 0.674, so Q₃ ≈ 66.7.

``check`` finds the quartile on the normal curve itself."""
from math import erf, sqrt

PARAMS = {'sd': 10}
ANSWER = 66.7
VARIANTS = [{'sd': 20}]


def solve(sd=10):
    z = 0.67 + 0.01 * (0.25 - 0.2486) / (0.2518 - 0.2486)
    return round(60 + sd * z, 1)


def check(sd=10):
    lo, hi = 60.0, 60.0 + 5 * sd
    for _ in range(80):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if (1 + erf((m - 60) / sd / sqrt(2))) / 2 < 0.75 else (lo, m)
    return round(lo, 1)
