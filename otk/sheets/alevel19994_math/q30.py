"""ข้อ 30 — 4 = (4·1 + 6·4)/10 + 0.4·0.6·(ā − b̄)², so (ā − b̄)² = 1.2/0.24 = 5.

Standard deviations and variance are those of a population. ``check`` builds data and moves group 2."""
import statistics
from fractions import Fraction

PARAMS = {'n': (4, 6), 'sd': (1, 2), 'var': 4}
ANSWER = 5
VARIANTS = [{'var': 7}, {'sd': (2, 1), 'var': 8.2}, {'n': (6, 4), 'var': 5.8}]


def solve(n=(4, 6), sd=(1, 2), var=4):
    total = sum(n)
    within = Fraction(n[0] * sd[0] ** 2 + n[1] * sd[1] ** 2, total)
    return (Fraction(str(var)) - within) * total ** 2 / (n[0] * n[1])


def check(n=(4, 6), sd=(1, 2), var=4):
    a = [-sd[0], sd[0]] * (n[0] // 2)
    b = [-sd[1], sd[1]] * (n[1] // 2)
    lo, hi = 0.0, 100.0
    for _ in range(100):
        gap = (lo + hi) / 2
        lo, hi = (gap, hi) if statistics.pvariance(a + [x + gap for x in b]) < var else (lo, gap)
    return lo * lo
