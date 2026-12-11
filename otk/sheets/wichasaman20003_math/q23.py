"""ข้อ 23 — in a geometric sequence of 11 terms, x₁x₁₁ = x₂x₁₀ = … = x₆², so the product is x₆¹¹ and the median x₆ = 2³ · 3² = 72.

The answer is the median for product 2^(11a) · 3^(11b) (all terms positive). ``check`` builds a concrete
sequence with that product and takes its median."""

import statistics
from fractions import Fraction

PARAMS = {'a': 3, 'b': 2, 'n': 11}
ANSWER = 72
VARIANTS = [{'a': 1, 'b': 1}, {'n': 7}, {'a': 0, 'b': 4, 'n': 5}]


def solve(a=3, b=2, n=11):
    return 2 ** a * 3 ** b


def check(a=3, b=2, n=11):
    r = Fraction(3, 2)
    mid = Fraction(2 ** a * 3 ** b)
    x1 = mid / r ** (n // 2)
    seq = [x1 * r ** i for i in range(n)]
    p = 1
    for t in seq:
        p *= t
    assert p == Fraction(2 ** (n * a) * 3 ** (n * b))
    return statistics.median(seq)
