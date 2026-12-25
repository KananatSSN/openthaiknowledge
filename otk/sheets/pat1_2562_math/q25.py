"""ข้อ 25 — the 31 values have variance d²(31² − 1)/12 = 80d² = 320, so d = 2 and the mean is 2 + 15d = 32.

``check`` works out the variance for d = 1 from the definition, scales it, and averages the data."""
import math
from fractions import Fraction

PARAMS = {'first': 2, 'n': 31, 'variance': 320}
ANSWER = 32
VARIANTS = [{'variance': 720}, {'n': 5, 'variance': 18}, {'first': -4, 'n': 12, 'variance': 100}]


def solve(first, n, variance):
    d = math.sqrt(Fraction(12 * variance, n * n - 1))
    return first + (n - 1) * d / 2


def check(first, n, variance):
    base = list(range(n))
    mean = Fraction(sum(base), n)
    unit = sum((x - mean) ** 2 for x in base) / n
    d = math.sqrt(variance / unit)
    data = [first + k * d for k in range(n)]
    return sum(data) / n
