"""ข้อ 20 — a₁₃ = 76, and Σaₙ/4ⁿ⁻¹ = 4a₁/3 + 4d/9 = 8. So a₁ + 12d = 76, 3a₁ + d = 18: a₁ = 4, d = 6, a₁₀₀ = 598.

``check`` adds terms for the two basic sequences and solves for a₁ and d."""
from fractions import Fraction

PARAMS = {'s25': 1900, 'inf': 8, 'n': 100}
ANSWER = 598
VARIANTS = [{'n': 10}, {'s25': 1000}, {'inf': 20, 's25': 2500}]


def solve(s25, inf, n):
    mid, k = Fraction(s25, 25), Fraction(9 * inf, 4)     # a₁ + 12d and 3a₁ + d
    d = (3 * mid - k) / 35
    return mid + (n - 13) * d


def check(s25, inf, n):
    p = (25, sum(range(25)))
    q = (sum(0.25 ** j for j in range(60)), sum(j * 0.25 ** j for j in range(60)))
    den = p[0] * q[1] - p[1] * q[0]
    a1, d = (s25 * q[1] - p[1] * inf) / den, (p[0] * inf - q[0] * s25) / den
    return a1 + (n - 1) * d
