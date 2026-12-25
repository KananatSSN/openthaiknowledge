"""ข้อ 29 — both parts are b/√(a² + b²) = sin β, so sin β = 0.5.

The sum is ``s``. ``check`` finds a/b by bisection in the printed equation."""
import math
from fractions import Fraction

PARAMS = {'s': 1}
ANSWER = Fraction(1, 2)
VARIANTS = [{'s': Fraction(6, 5)}, {'s': Fraction(1, 2)}, {'s': Fraction(8, 5)}]


def solve(s):
    return Fraction(s) / 2


def check(s):
    f = lambda a: math.cos(math.asin(a / math.hypot(a, 1))) + math.sin(math.acos(a / math.hypot(a, 1)))
    lo, hi = 1e-6, 1e6
    for _ in range(200):
        a = math.sqrt(lo * hi)
        lo, hi = (a, hi) if f(a) > s else (lo, a)
    return math.sin(math.pi / 2 - math.atan(lo))
