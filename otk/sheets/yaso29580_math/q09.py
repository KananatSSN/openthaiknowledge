"""ข้อ 1.9 — n³ + 1 = (n + 1)(n² − n + 1) and m³ − 1 = (m − 1)(m² + m + 1) with m² + m + 1 = (m + 1)² − (m + 1) + 1, so the quotient
telescopes to (N + 1)N(N − 1)/6 = 20825 for N = 50, and 20825/25 = 833.

The answer is the quotient for top N and divisor d. ``check`` multiplies the factors out."""

from fractions import Fraction

PARAMS = {'N': 50, 'd': 25}
ANSWER = 833
VARIANTS = [{'N': 20, 'd': 10}, {'N': 30}, {'N': 10, 'd': 3}]


def solve(N=50, d=25):
    v = Fraction((N + 1) * N * (N - 1), 6 * d)
    return int(v) if v.denominator == 1 else float(v)


def check(N=50, d=25):
    num = Fraction(1)
    for n in range(3, N + 1):
        num *= n ** 3 + 1
    den = Fraction(d)
    for m in range(2, N):
        den *= m ** 3 - 1
    v = num / den
    return int(v) if v.denominator == 1 else float(v)
