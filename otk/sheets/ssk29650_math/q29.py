"""ข้อ 1.29 — (2 × 18 + 3 × 17 + 5 × 16)/10 = 16.7 s.

The answer is the average. ``check`` lists every run."""

from fractions import Fraction

PARAMS = {'days': ((2, 18), (3, 17), (5, 16))}
ANSWER = 16.7
VARIANTS = [{'days': ((2, 18), (3, 17))}, {'days': ((4, 15), (1, 20))}, {'days': ((1, 10), (1, 20), (2, 15))}]
TOL = 1e-9


def solve(days=((2, 18), (3, 17), (5, 16))):
    v = Fraction(sum(n * t for n, t in days), sum(n for n, t in days))
    return float(v)


def check(days=((2, 18), (3, 17), (5, 16))):
    runs = [t for n, t in days for _ in range(n)]
    return sum(runs) / len(runs)
