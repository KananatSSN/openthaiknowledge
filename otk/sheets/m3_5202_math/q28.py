"""ข้อ 28 — 4π(3² + 4² + 5²) = 200π = 628 with π = 3.14 (option 4).

The answer is the total area for the radii. ``check`` sums latitude bands."""

from fractions import Fraction

PARAMS = {'radii': (3, 4, 5), 'pi': '3.14'}
ANSWER = 628
VARIANTS = [{'radii': (1, 2, 3)}, {'radii': (5, 5)}, {'radii': (2, 6, 9)}]
TOL = 1e-6


def solve(radii=(3, 4, 5), pi='3.14'):
    v = 4 * Fraction(pi) * sum(r * r for r in radii)
    return int(v) if v.denominator == 1 else float(v)


def check(radii=(3, 4, 5), pi='3.14'):
    import math
    N = 20000
    tot = 0.0
    for r in radii:
        tot += sum(2 * math.pi * r * math.sin(math.pi * (i + 0.5) / N) * r * math.pi / N for i in range(N))
    v = tot * float(Fraction(pi)) / math.pi
    return int(round(v)) if abs(v - round(v)) < 1e-6 else v
