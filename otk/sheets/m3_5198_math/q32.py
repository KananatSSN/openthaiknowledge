"""ข้อ 32 — slant 13 and height 12 give r = 5; the visible hemisphere is 2πr² = 50π ≈ 157 with π = 3.14 (option 2).

The answer is 2πr² for slant sl and height h. ``check`` sums latitude bands on the hemisphere."""

from fractions import Fraction

PARAMS = {'sl': 13, 'h': 12, 'pi': '3.14'}
ANSWER = 157
VARIANTS = [{'sl': 5, 'h': 4}, {'sl': 17, 'h': 15}, {'sl': 25, 'h': 24}]
TOL = 1e-6
NOTE = "The ice cream's radius equals the cone's opening (5 cm); π = 3.14 as the options assume."


def solve(sl=13, h=12, pi='3.14'):
    import math
    r = math.isqrt(sl * sl - h * h)
    v = 2 * Fraction(pi) * r * r
    return int(v) if v.denominator == 1 else float(v)


def check(sl=13, h=12, pi='3.14'):
    import math
    r = math.sqrt(sl * sl - h * h)
    N = 20000
    tot = sum(2 * math.pi * r * math.sin(math.pi / 2 * (i + 0.5) / N) * r * math.pi / 2 / N for i in range(N))
    v = tot * float(Fraction(pi)) / math.pi
    return int(round(v)) if abs(v - round(v)) < 1e-6 else v
