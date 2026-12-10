"""ข้อ 28 — r = 7: 4πr² = 196π = 616 with π = 22/7 (option 3).

The answer is the area for diameter d. ``check`` sums latitude bands."""

from fractions import Fraction

PARAMS = {'d': 14, 'pi': '22/7'}
ANSWER = 616
VARIANTS = [{'d': 7}, {'d': 21}, {'d': 28}]
TOL = 1e-6
NOTE = 'π = 22/7 as in ข้อ 26 (the printed options assume it).'


def solve(d=14, pi='22/7'):
    v = 4 * Fraction(pi) * Fraction(d, 2) ** 2
    return int(v) if v.denominator == 1 else float(v)


def check(d=14, pi='22/7'):
    import math
    r = d / 2
    N = 20000
    tot = sum(2 * math.pi * r * math.sin(math.pi * (i + 0.5) / N) * r * math.pi / N for i in range(N))
    v = tot * float(Fraction(pi)) / math.pi
    return int(round(v)) if abs(v - round(v)) < 1e-6 else v
