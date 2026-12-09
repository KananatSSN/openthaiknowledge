"""ข้อ 11 — a cylinder of diameter 1 cm and height 7/π cm holds π(1/2)²(7/π) = 1.75 cm³; leaking 0.05 cm³ an hour, it empties in 35 hours.

The answer is the time in hours. ``check`` sums thin slices of the cylinder.
"""

import math

PARAMS = {"d": 1.0, "hpi": 7.0, "rate": 0.05}
ANSWER = 35.0
VARIANTS = [{"d": 2.0}, {"hpi": 3.0}, {"rate": 0.25}]
TOL = 1e-6


def solve(d=1.0, hpi=7.0, rate=0.05):
    return math.pi * (d / 2) ** 2 * (hpi / math.pi) / rate


def check(d=1.0, hpi=7.0, rate=0.05):
    n = 10000
    dh = hpi / math.pi / n
    vol = sum(math.pi * (d / 2) ** 2 * dh for _ in range(n))
    return vol / rate
