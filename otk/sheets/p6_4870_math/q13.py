"""ข้อ 13 — half of (22/7)·7² is 77 in² (option 3).

The answer is the semicircle's area for diameter d. ``check`` sums strips."""

from fractions import Fraction

PARAMS = {'d': 14, 'pi': '22/7'}
ANSWER = 77
VARIANTS = [{'d': 28}, {'d': 7}, {'d': 42}]
TOL = 1e-5


def solve(d=14, pi='22/7'):
    v = Fraction(pi) * Fraction(d, 2) ** 2 / 2
    return int(v) if v.denominator == 1 else float(v)


def check(d=14, pi='22/7'):
    import math
    r = d / 2
    N = 200000
    a = sum(2 * math.sqrt(max(r * r - (-r + (i + 0.5) * 2 * r / N) ** 2, 0)) * 2 * r / N for i in range(N)) / 2
    return a * float(Fraction(pi)) / math.pi
