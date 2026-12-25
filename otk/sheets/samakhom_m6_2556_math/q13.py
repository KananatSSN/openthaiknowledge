"""ข้อ 13 — tan θ = (√(1 + t²) − 1)/t with t = m/n, which is m/(n + √(n² + m²)): choice 3.

The answer is that value for ``m`` = 3 and ``n`` = 4, 3/(4 + 5). ``check`` finds θ by bisection."""
import math
from fractions import Fraction

PARAMS = {'m': 3, 'n': 4}
ANSWER = Fraction(1, 3)
VARIANTS = [{'m': 1, 'n': 2}, {'m': 5, 'n': 12}, {'m': 2, 'n': 7}]


def solve(m, n):
    return m / (n + math.sqrt(n * n + m * m))


def check(m, n):
    lo, hi = 0.0, math.pi / 8
    for _ in range(100):
        t = (lo + hi) / 2
        lo, hi = (t, hi) if math.tan(2 * t) < m / n else (lo, t)
    return math.tan(lo)
