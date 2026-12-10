"""ข้อ 31 — r = 14: 4πr² = 784π = 2464 with π = 22/7 (option 3).

The answer is the area for diameter d. ``check`` sums latitude bands."""

from fractions import Fraction

PARAMS = {'d': 28, 'pi': '22/7'}
ANSWER = 2464
VARIANTS = [{'d': 14}, {'d': 42}, {'d': 7}]
TOL = 1e-6
NOTE = 'The paper gives no π here; the key uses 22/7.'


def solve(d=28, pi='22/7'):
    v = 4 * Fraction(pi) * Fraction(d, 2) ** 2
    return int(v) if v.denominator == 1 else float(v)


def check(d=28, pi='22/7'):
    import math
    r = d / 2
    N = 20000
    tot = sum(2 * math.pi * r * math.sin(math.pi * (i + 0.5) / N) * r * math.pi / N for i in range(N))
    v = tot * float(Fraction(pi)) / math.pi
    return int(round(v)) if abs(v - round(v)) < 1e-6 else v
