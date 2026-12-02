"""Experiment 2a: ความถี่เชิงมุมกำลังสองจากการจับเวลา. Source readings or explicitly synthetic variants."""

from math import pi


def solve(times=(10.0, 9.95, 10.09), cycles=10):
    return (2 * pi * cycles / (sum(times) / len(times))) ** 2


def check(times=(10.0, 9.95, 10.09), cycles=10):
    # Frequency that gives exactly cycles turns in the mean recorded duration.
    elapsed = sum(times) / len(times)
    lo, hi = 0.0, 1000.0
    for _ in range(100):
        omega = (lo + hi) / 2
        if omega * elapsed / (2 * pi) < cycles:
            lo = omega
        else:
            hi = omega
    return ((lo + hi) / 2) ** 2


PARAMS = {"times": (10.0, 9.95, 10.09), "cycles": 10}
VARIANTS = [
    {"times": (8.0, 7.96, 8.072000000000001), "cycles": 10},
    {"times": (11.0, 10.945, 11.099), "cycles": 10},
    {"times": (13.0, 12.934999999999999, 13.117), "cycles": 10},
]
TOL = 1e-08
ANSWER = 39.37335200194867
