"""ข้อ 27 — −2/(3x) = 1/(1 − x²) gives x = −1/2 or 2, and only |x| < 1 counts: the sum is −1/2.

``check`` adds the series and looks for sign changes in (−1, 1); k is the numerator 2."""
from math import sqrt

PARAMS = {'k': 2}
ANSWER = -1 / 2
VARIANTS = [{'k': 8}]


def solve(k=2):
    # kx² − 3x − k = 0
    return (3 - sqrt(9 + 4 * k * k)) / (2 * k)


def check(k=2):
    def gap(x):
        s, power = 0.0, 1.0
        for _ in range(2000):
            s += power
            power *= x * x
        return -k / (3 * x) - s
    total = 0
    for side in (-1, 1):
        xs = [side * (i + 0.5) / 50 for i in range(49)]
        for lo, hi in zip(xs, xs[1:]):
            if gap(lo) * gap(hi) < 0:
                up = gap(hi) > 0
                for _ in range(50):
                    x = (lo + hi) / 2
                    lo, hi = (x, hi) if (gap(x) < 0) == up else (lo, x)
                total += lo
    return total
