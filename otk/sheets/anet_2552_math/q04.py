"""ข้อ 4 — with t = |x + 1|: t² − 4 ≤ 25, t ≤ √29 ≈ 5.39, so x runs from −6.39 to 4.39 and x + y from −12.8 to 8.8. Only −11 fits.

25 is ``c``. The answer lists the true sentences for the sums 14, 11, −11, −14. ``check`` tries x and y in quarters."""
import math
from fractions import Fraction

PARAMS = {'c': 25}
ANSWER = (3,)
VARIANTS = [{'c': 45}, {'c': 60}, {'c': 12}]


def solve(c):
    t = math.sqrt(c + 4)
    return tuple(i for i, s in enumerate((14, 11, -11, -14), 1) if -2 - 2 * t <= s <= 2 * t - 2)


def check(c):
    X = {x for x in (Fraction(k, 4) for k in range(-80, 81)) if abs(abs(x + 1) + 2) * abs(abs(x + 1) - 2) <= c}
    return tuple(i for i, s in enumerate((14, 11, -11, -14), 1) if any(s - x in X for x in X))
