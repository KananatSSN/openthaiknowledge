"""ข้อ 21 — 70 is one SD above the mean with 84.13% below it; 50 is one SD below, so by symmetry 100 − 84.13 = 15.87% lie below.

The answer is the percentile rank of x. ``solve`` uses symmetry of the table entry; ``check`` integrates
the normal density numerically."""

import math

PARAMS = {'mean': 60, 'sd': 10, 'x_known': 70, 'pct_known': 84.13, 'x': 50}
ANSWER = 15.87
TOL = 5e-3
VARIANTS = [{'x': 70}, {'mean': 50, 'sd': 5, 'x_known': 55, 'x': 45}, {'sd': 20, 'x_known': 80, 'x': 40}]


def solve(mean=60, sd=10, x_known=70, pct_known=84.13, x=50):
    z, zk = (x - mean) / sd, (x_known - mean) / sd
    assert abs(abs(z) - abs(zk)) < 1e-12
    return pct_known if z > 0 else 100 - pct_known


def check(mean=60, sd=10, x_known=70, pct_known=84.13, x=50):
    z = (x - mean) / sd
    n, lo = 20000, -10.0
    h = (z - lo) / n
    f = lambda t: math.exp(-t * t / 2) / math.sqrt(2 * math.pi)
    s = f(lo) + f(z) + sum((4 if i % 2 else 2) * f(lo + i * h) for i in range(1, n))
    return 100 * s * h / 3
