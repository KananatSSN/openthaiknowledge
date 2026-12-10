"""ข้อ 35 — (1/3)(25π)(12) = 100π = 314 with π = 3.14 (option 2).

The answer is the volume for base area kπ and height h. ``check`` sums thin discs."""

from fractions import Fraction

PARAMS = {'k': 25, 'h': 12, 'pi': '3.14'}
ANSWER = 314
VARIANTS = [{'h': 9}, {'k': 16}, {'k': 36, 'h': 5}]
TOL = 1e-6


def solve(k=25, h=12, pi='3.14'):
    v = Fraction(k * h, 3) * Fraction(pi)
    return int(v) if v.denominator == 1 else float(v)


def check(k=25, h=12, pi='3.14'):
    N = 100000
    v = sum(k * (1 - (i + 0.5) / N) ** 2 * (h / N) for i in range(N)) * float(Fraction(pi))
    return int(round(v)) if abs(v - round(v)) < 1e-6 else v
