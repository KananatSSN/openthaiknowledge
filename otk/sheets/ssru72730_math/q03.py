"""ข้อ 1.3 — Σ_{n=1}^{N}1/(n(n + 1)) (N = 100) telescopes to 1 − 1/(N + 1) = 100/101.

The answer is the sum. ``check`` adds the terms with exact fractions.
"""

from fractions import Fraction

PARAMS = {"N": 100}
ANSWER = 100 / 101
VARIANTS = [{"N": 1}, {"N": 10}, {"N": 2561}]
TOL = 1e-12


def solve(N=100):
    return 1 - 1 / (N + 1)


def check(N=100):
    return float(sum(Fraction(1, n * (n + 1)) for n in range(1, N + 1)))
