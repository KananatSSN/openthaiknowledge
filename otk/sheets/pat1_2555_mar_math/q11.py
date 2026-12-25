"""ข้อ 11 — √(x + 1) = x − 5 gives x = 8 (3 fails). The second equation gives x = 4/9. Product 32/9.

With L = log₂ x, log₂ 3x + ½ log₂ 9x + ⅓ log₂ 27x = 3 log₂ 3 + (11/6)L, and 2 log₆₄ x = L/3. So (3/2)L = 3 − 3 log₂ 3
and L = 2 − 2 log₂ 3. The 5 is ``k`` and the 3 is ``c``. ``check`` solves both by bisection."""
import math
from fractions import Fraction

PARAMS = {'k': 5, 'c': 3}
ANSWER = Fraction(32, 9)
TOL = 1e-6
VARIANTS = [{'k': 1}, {'c': 6}, {'k': 11, 'c': Fraction(3, 2)}]


def solve(k, c):
    # x² − (2k + 1)x + k² − 1 = 0, the larger root
    x = ((2 * k + 1) + math.sqrt((2 * k + 1) ** 2 - 4 * (k * k - 1))) / 2
    return x * 2 ** (2 * float(c) / 3) / 9


def check(k, c):
    def root(f, lo, hi):
        assert f(lo) * f(hi) < 0
        for _ in range(200):
            m = (lo + hi) / 2
            lo, hi = (m, hi) if f(m) * f(lo) > 0 else (lo, m)
        return lo
    a = root(lambda x: math.sqrt(x + 1) + k - x, 0.01, 1000)
    b = root(lambda x: math.log(3 * x, 2) + math.log(9 * x, 4) + math.log(27 * x, 8) - float(c) - 2 * math.log(x, 64), 1e-6, 1e6)
    return a * b
