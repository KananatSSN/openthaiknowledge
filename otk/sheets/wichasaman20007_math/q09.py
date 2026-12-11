"""ข้อ 9 — over a common denominator the difference is (3n³ − 2n²)/((n² + 2)(n + 3)) → 3.

n³/(n² + p) − n²/(n + q); the limit is q. ``check`` evaluates exactly at n = 10⁷."""
from fractions import Fraction

PARAMS = {'p': 2, 'q': 3}
ANSWER = 3
TOL = 1e-5
VARIANTS = [{'p': 7, 'q': 5}, {'q': -1}, {'p': 10, 'q': 1}]


def solve(p=2, q=3):
    return q


def check(p=2, q=3):
    n = 10 ** 7
    return float(Fraction(n ** 3, n * n + p) - Fraction(n * n, n + q))
