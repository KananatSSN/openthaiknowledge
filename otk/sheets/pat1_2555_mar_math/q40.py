"""ข้อ 40 — the bottom is 2 cos 2x = 2 sin² x (cot² x − 1). So the limit is (cot² x + cot x + 1)cosec⁴ x/(2(cot x + 1)) at cot x = 1: 3·4/4 = 3.

cot³ is cot``ⁿ`` with ``n`` = 3. ``check`` evaluates the fraction on both sides of π/4."""
import math
from fractions import Fraction

PARAMS = {'n': 3}
ANSWER = 3
TOL = 1e-5
VARIANTS = [{'n': 1}, {'n': 2}, {'n': 5}]


def solve(n):
    # (cotⁿ − 1)/(cot² − 1) tends to n/2; cosec² x/(2 sin² x) is 2
    return Fraction(n, 2) * 2


def check(n):
    def g(x):
        c = 1 / math.tan(x)
        return (c ** n - 1) / math.sin(x) ** 2 / (1 + math.cos(2 * x) - 2 * math.sin(x) ** 2)
    return (g(math.pi / 4 + 1e-4) + g(math.pi / 4 - 1e-4)) / 2
