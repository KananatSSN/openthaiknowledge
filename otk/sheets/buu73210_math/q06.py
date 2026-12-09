"""ข้อ 6 — CPI 110 → 144.1: inflation (144.1 − 110)/110 = 31%.

The answer is 31. ``check`` solves 110(1 + r) = 144.1 for r by bisection."""

from ._money import bisect

PARAMS = {"c0": 110.0, "c1": 144.1}
ANSWER = 31.0
VARIANTS = [{"c1": 121.0}, {"c0": 100.0}, {"c0": 105.0, "c1": 99.75}]
TOL = 1e-6


def solve(c0=110.0, c1=144.1):
    return 100 * (c1 - c0) / c0


def check(c0=110.0, c1=144.1):
    return 100 * bisect(lambda r: c0 * (1 + r) - c1, -0.99, 10.0)
