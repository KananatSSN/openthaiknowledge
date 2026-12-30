"""ข้อ 21 — Power goes with V², so V = 12√(3/4) = 6√3 ≈ 10.39 volts.

``check`` finds the voltage by halving; cut is the loss in per cent."""
from math import sqrt

PARAMS = {'cut': 25}
ANSWER = 6 * sqrt(3)
TOL = 1e-6
VARIANTS = [{'cut': 50}]


def solve(cut=25):
    return 12 * sqrt(1 - cut / 100)


def check(cut=25):
    power, lo, hi = 12 ** 2 / 9 * (100 - cut) / 100, 0.0, 12.0
    for _ in range(100):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if mid * mid / 9 < power else (lo, mid)
    return lo

