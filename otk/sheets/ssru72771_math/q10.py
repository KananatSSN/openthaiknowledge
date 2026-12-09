"""ข้อ 10 — Sₙ = n/(n² + 1) is bounded and bₖ = arctan(1/kᵖ) (p = 1) decreases to 0, so Σ aₖbₖ converges by Dirichlet's test.

A proof item; the answer records the sum Σ aₖbₖ with aₖ = Sₖ − Sₖ₋₁ (S₀ = 0). ``solve`` uses Abel summation, Σ Sₖ(bₖ − bₖ₊₁) (the
term Sₙbₙ₊₁ → 0); ``check`` adds aₖbₖ directly. Both run to k = 2·10⁵.
"""

import math

PARAMS = {"p": 1.0}
ANSWER = 0.272294
VARIANTS = [{"p": 2.0}, {"p": 0.5}, {"p": 3.0}]
TOL = 1e-5
NOTE = "A proof by Dirichlet's test; recorded as the value of the convergent series (to 6 places)."
N = 2 * 10 ** 5


def _S(n):
    return n / (n * n + 1)


def _b(k, p):
    return math.atan(k ** -p)


def solve(p=1.0):
    return round(sum(_S(k) * (_b(k, p) - _b(k + 1, p)) for k in range(1, N + 1)), 6)


def check(p=1.0):
    return round(sum((_S(k) - _S(k - 1)) * _b(k, p) for k in range(1, N + 1)), 6)
