"""ข้อ 18 — the right limit at 1 is ¼ ÷ ½ = ½ = f(1)/8, so f(1) = 4 and g(4) = (√7 − 2)/(2 − 1).

7 of |x| + 7 is ``c``. ``check`` finds the limit numerically."""
import math

PARAMS = {'c': 7}
ANSWER = math.sqrt(7) - 2
TOL = 1e-6
VARIANTS = [{'c': 17}, {'c': 31}, {'c': 3}]


def solve(c):
    f1 = (1 + c) / 2
    return (math.sqrt(f1 + 3) - 2) / (math.sqrt(f1) - 1)


def check(c):
    g = lambda x: (math.sqrt(x + 3) - 2) / (math.sqrt(x) - 1)
    limit = 2 * g(1 + 1e-4) - g(1 + 2e-4)
    return g(limit * (1 + c))
