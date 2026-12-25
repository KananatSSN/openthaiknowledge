"""ข้อ 33 — the bracket is 1² + 2² + … + n² ≈ n³/3, so k = 3 and L = ⅓: 6(L + k) = 20.

In general the bracket is multiplied by ``c`` = 1. ``check`` adds the squares and reads k and L from n and 2n."""
import math
from fractions import Fraction

PARAMS = {'c': 1}
ANSWER = 20
TOL = 1e-6
VARIANTS = [{'c': 2}, {'c': 5}, {'c': Fraction(1, 2)}]


def solve(c):
    return 6 * (Fraction(c) / 3 + 3)


def check(c):
    total, at = 0, {}
    for j in range(1, 40001):
        total += j * j
        if j in (20000, 40000):
            at[j] = float(c * total)
    k = round(math.log2(at[40000] / at[20000]))
    return 6 * (2 * at[40000] / 40000 ** k - at[20000] / 20000 ** k + k)
