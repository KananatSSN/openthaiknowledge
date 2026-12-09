"""ข้อ 6 — (1/2 − 1)(1/3 + 1)(1/4 − 1)…(1/2023 + 1), N = 2023 = 2m + 1: the factors pair to Π (2j − 1)(2j + 2)/((2j)(2j + 1)) =
(m + 1)/(2m + 1), with m minus signs: −1012/2023.

The answer is the product. ``check`` multiplies the factors in exact arithmetic.
"""

from fractions import Fraction

PARAMS = {"N": 2023}
ANSWER = -1012 / 2023
VARIANTS = [{"N": 5}, {"N": 101}, {"N": 2025}]
TOL = 1e-15


def solve(N=2023):
    m = (N - 1) // 2
    return float((-1) ** m * Fraction(m + 1, 2 * m + 1))


def check(N=2023):
    p = Fraction(1)
    for k in range(2, N + 1):
        p *= Fraction(1, k) + (-1 if k % 2 == 0 else 1)
    return float(p)
