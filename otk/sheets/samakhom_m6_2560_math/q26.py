"""ข้อ 26 — (x − 2y)² = xy with x > 2y gives x = 4y, and 27ʸ + 27ʸ = 6: y = 1/3, x = 4/3.

``s`` is the 6. The answer is (x, y). ``check`` uses bisection twice."""
import math
from fractions import Fraction

PARAMS = {'s': 6}
ANSWER = (Fraction(4, 3), Fraction(1, 3))
VARIANTS = [{'s': 18}, {'s': 54}, {'s': 10}]


def solve(s):
    y = math.log(s / 2, 27)
    return 4 * y, y


def check(s):
    def x_of(y):
        lo, hi = 2 * y, 100 * y                           # 2 log(x − 2y) − log x rises
        for _ in range(80):
            x = (lo + hi) / 2
            lo, hi = (x, hi) if (x - 2 * y) ** 2 < x * y else (lo, x)
        return lo
    lo, hi = 1e-6, 5.0
    for _ in range(80):
        y = (lo + hi) / 2
        lo, hi = (y, hi) if 3 ** (x_of(y) - y) + 27 ** y < s else (lo, y)
    return x_of(lo), lo
