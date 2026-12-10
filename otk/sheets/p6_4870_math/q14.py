"""ข้อ 14 — 3.14·10² = 314 m² (option 1).

The answer is πr². ``check`` sums strips."""

from fractions import Fraction

PARAMS = {'r': 10, 'pi': '3.14'}
ANSWER = 314
VARIANTS = [{'r': 5}, {'r': 20}, {'r': 3}]
TOL = 1e-5


def solve(r=10, pi='3.14'):
    v = Fraction(pi) * r * r
    return int(v) if v.denominator == 1 else float(v)


def check(r=10, pi='3.14'):
    import math
    N = 200000
    a = sum(2 * math.sqrt(max(r * r - (-r + (i + 0.5) * 2 * r / N) ** 2, 0)) * 2 * r / N for i in range(N))
    return a * float(Fraction(pi)) / math.pi
