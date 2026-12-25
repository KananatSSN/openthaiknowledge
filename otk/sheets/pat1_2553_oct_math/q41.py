"""ข้อ 41 — 1/√Sₖ = 2/(k(k + 1)) = 2/k − 2/(k + 1), and the sum tends to 2.

The sum starts at k = ``m``. ``check`` adds the cubes and compares two large n."""
import math
from fractions import Fraction

PARAMS = {'m': 1}
ANSWER = 2
TOL = 1e-6
VARIANTS = [{'m': 2}, {'m': 4}, {'m': 5}]


def solve(m):
    return Fraction(2, m)


def check(m):
    cubes, total, at = 0, 0.0, {}
    for k in range(1, 20001):
        cubes += k ** 3
        if k >= m:
            total += 1 / math.sqrt(cubes)
        at[k] = total
    return 2 * at[20000] - at[10000]
