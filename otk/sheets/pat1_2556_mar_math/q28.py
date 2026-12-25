"""ข้อ 28 — squaring: sin x cos x = (16/9 − 1)/2 = 7/18. The expression is 1/(sin x cos x) = 18/7: 324 + 49 = 373.

``s`` is the 4/3. ``check`` finds x by bisection and recovers the fraction."""
import math
from fractions import Fraction

PARAMS = {'s': Fraction(4, 3)}
ANSWER = 373
VARIANTS = [{'s': Fraction(5, 4)}, {'s': Fraction(6, 5)}, {'s': Fraction(1, 2)}]


def solve(s):
    r = 2 / (s * s - 1)
    return r.numerator ** 2 + r.denominator ** 2


def check(s):
    lo, hi = math.pi / 4, 5 * math.pi / 4                # sin x + cos x falls here
    for _ in range(100):
        x = (lo + hi) / 2
        lo, hi = (x, hi) if math.sin(x) + math.cos(x) > s else (lo, x)
    r = Fraction((1 + math.tan(lo) ** 2) / math.tan(lo)).limit_denominator(100)
    return r.numerator ** 2 + r.denominator ** 2
