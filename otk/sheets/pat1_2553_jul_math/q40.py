"""ข้อ 40 — the limit is k, and the series is 15/(1 − 2/5) = 25.

``first`` and ``ratio`` are the 15 and 2/5. ``check`` adds the series and tests k at a large n."""
from fractions import Fraction

PARAMS = {'first': 15, 'ratio': Fraction(2, 5)}
ANSWER = 25
TOL = 1e-6
VARIANTS = [{'first': 6}, {'ratio': Fraction(1, 4)}, {'ratio': Fraction(-1, 2)}]


def solve(first, ratio):
    return first / (1 - ratio)


def check(first, ratio):
    total = float(sum(first * ratio ** j for j in range(100)))
    n = 10 ** 9
    # (k(n⁵ + n) + 3n⁴ + 2)/(n + 2)⁵ = total, solved for k
    return float((Fraction(total) * (n + 2) ** 5 - 3 * n ** 4 - 2) / (n ** 5 + n))
