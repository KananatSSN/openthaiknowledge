"""ข้อ 47 — in the first room s = 0.2x̄ and (65 − x̄)/(0.2x̄) = 1.5, x̄ = 50. The 70 students total 4550, so the second room has 2550/30 = 85, and
ข has 85 − 24 = 61.

``z`` are the two standard marks. ``check`` finds the first mean by bisection."""
from fractions import Fraction

PARAMS = {'z': (Fraction(3, 2), -2), 'sd': 12}
ANSWER = 61
VARIANTS = [{'z': (0, 1)}, {'sd': 5}, {'z': (Fraction(5, 2), Fraction(-3, 2)), 'sd': 6}]


def solve(z, sd):
    first = 65 / (1 + z[0] / Fraction(5))
    return (65 * 70 - 40 * first) / 30 + z[1] * sd


def check(z, sd):
    lo, hi = 1.0, 1000.0
    for _ in range(100):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if (65 - m) / (0.2 * m) > z[0] else (lo, m)
    second = 65 + (65 - m) * 40 / 30                      # the rooms balance about 65
    return round(second + float(z[1]) * sd, 7)
