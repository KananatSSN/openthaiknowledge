"""ข้อ 20 — (1 − 1/3)(1 − 1/4)…(1 − 1/2024) telescopes to 2/2024 = 1/1012.

The answer is the product. ``check`` multiplies exactly."""

from fractions import Fraction

PARAMS = {'N': 2024}
ANSWER = 1 / 1012
VARIANTS = [{'N': 4}, {'N': 10}, {'N': 99}]
TOL = 1e-15


def solve(N=2024):
    return float(Fraction(2, N))


def check(N=2024):
    p = Fraction(1)
    for k in range(3, N + 1):
        p *= 1 - Fraction(1, k)
    return float(p)
