"""ข้อ 8 — Σ (1/bᵏ)(b − 1 − 1/b^(k−1) + 1/b^(k+1)) (b = 2023): (b − 1)·1/(b − 1) = 1, and Σ (1/b^(2k+1) − 1/b^(2k−1)) telescopes to −1/b;
total 1 − 1/b = 2022/2023.

The answer is the sum. ``check`` adds 40 terms in exact arithmetic.
"""

from fractions import Fraction

PARAMS = {"b": 2023}
ANSWER = 2022 / 2023
VARIANTS = [{"b": 2}, {"b": 3}, {"b": 10}]
TOL = 1e-9


def solve(b=2023):
    return 1 - 1 / b


def check(b=2023):
    B = Fraction(b)
    return float(sum((1 / B ** k) * (B - 1 - 1 / B ** (k - 1) + 1 / B ** (k + 1)) for k in range(1, 41)))
