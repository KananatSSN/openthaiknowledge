"""ข้อ 34 — (1/3)π·5²·21 = 175π = 550 with π = 22/7 (option 1).

The answer is the volume for diameter d and height h. ``check`` sums thin discs."""

from fractions import Fraction

PARAMS = {'d': 10, 'h': 21, 'pi': '22/7'}
ANSWER = 550
VARIANTS = [{'h': 42}, {'d': 14}, {'d': 6, 'h': 7}]
TOL = 1e-6


def solve(d=10, h=21, pi='22/7'):
    v = Fraction(pi) * Fraction(d, 2) ** 2 * h / 3
    return int(v) if v.denominator == 1 else float(v)


def check(d=10, h=21, pi='22/7'):
    N = 100000
    r = d / 2
    tot = sum((r * (1 - (i + 0.5) / N)) ** 2 * (h / N) for i in range(N))
    v = tot * float(Fraction(pi))
    return int(round(v)) if abs(v - round(v)) < 1e-6 else v
