"""ข้อ 25 — the standard deviation is 0.125 · 40 = 5. Measured from a wrong mean m, the "variance" is 25 + (40 − m)² = 34, so
m = 37.

``check`` builds 60 numbers with the true mean and spread and finds m by bisection."""
import math
from fractions import Fraction

PARAMS = {'mean': 40, 'cv': Fraction(1, 8), 'wrong': 34}
ANSWER = 37
VARIANTS = [{'wrong': 26}, {'wrong': 41}, {'mean': 50, 'cv': Fraction(1, 10), 'wrong': 61}]


def solve(mean, cv, wrong):
    return mean - math.sqrt(wrong - (cv * mean) ** 2)


def check(mean, cv, wrong):
    data = [float(mean + s * cv * mean) for s in [1, -1] * 30]
    lo, hi = mean - 100.0, float(mean)
    for _ in range(100):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if sum((x - m) ** 2 for x in data) / 60 > wrong else (lo, m)
    return lo
