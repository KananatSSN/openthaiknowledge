"""ข้อ 62 — z = 1.96 and z = −0.44, 2.4 deviations apart.

``check`` finds both points on the normal curve."""
from math import erf, sqrt

PARAMS = {'s': 10}
ANSWER = 24
TOL = 1e-3
VARIANTS = [{'s': 5}, {'s': 15}]


def solve(s=10):
    return s * (1.96 + 0.44)


def check(s=10):
    def at(share):
        lo, hi = -10.0, 10.0
        for _ in range(100):
            z = (lo + hi) / 2
            lo, hi = (z, hi) if (1 + erf(z / sqrt(2))) / 2 < share else (lo, z)
        return lo
    return s * (at(0.975) - at(0.33))
