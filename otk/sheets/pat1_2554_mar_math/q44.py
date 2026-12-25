"""ข้อ 44 — (x − 3)/(√(2x + 10) − √(x + 13)) = √(2x + 10) + √(x + 13) → 4 + 4 = 8.

The roots are √(2x + ``c``) and √(x + c + 3). ``check`` takes x near 3."""
import math

PARAMS = {'c': 10}
ANSWER = 8
TOL = 1e-6
VARIANTS = [{'c': 3}, {'c': -2}, {'c': 19}]


def solve(c):
    return 2 * math.sqrt(6 + c)


def check(c):
    f = lambda x: (x - 3) / (math.sqrt(2 * x + c) - math.sqrt(x + c + 3))
    return (f(3 + 1e-4) + f(3 - 1e-4)) / 2
