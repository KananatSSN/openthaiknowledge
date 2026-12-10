"""ข้อ 8 — (1/b^(k²))(1 − b^(2k)/b + (bᵏ/b)ᵏ) = b^(−k²) − b^(−(k−1)²) + b^(−k) (b = π): the first two telescope to 0 − 1 = −1 and the last is
geometric, 1/(b − 1); the sum is 1/(b − 1) − 1 = (2 − b)/(b − 1).

The answer is the sum. ``check`` adds the printed terms as written for k up to the largest K with b^(K² − K) < 10³⁰⁰.
"""

import math

PARAMS = {"b": math.pi}
ANSWER = (2 - math.pi) / (math.pi - 1)
VARIANTS = [{"b": 2.0}, {"b": 3.0}, {"b": 10.0}]
TOL = 1e-8


def solve(b=math.pi):
    return (2 - b) / (b - 1)


def check(b=math.pi):
    K = 1
    while ((K + 1) ** 2 - (K + 1)) * math.log10(b) < 300:
        K += 1
    return sum(b ** -(k * k) * (1 - b ** (2 * k) / b + (b ** k / b) ** k) for k in range(1, K + 1))
