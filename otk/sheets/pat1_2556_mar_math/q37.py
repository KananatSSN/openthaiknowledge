"""ข้อ 37 — aₙ/(aₙ − 1) = n(n + 1)/((n − 1)(n + 2)), and the product is 3n/(n + 2) → 3.

The product starts at ``start`` (2 as printed). ``check`` multiplies many factors and removes the 1/n error."""
from fractions import Fraction

PARAMS = {'start': 2}
ANSWER = 3
TOL = 1e-5
VARIANTS = [{'start': 3}, {'start': 4}, {'start': 10}]


def solve(start):
    return Fraction(start + 1, start - 1)


def check(start):
    total = start * (start - 1) // 2
    product, kept = 1.0, {}
    for n in range(start, 20001):
        total += n
        product *= total / (total - 1)
        kept[n] = product
    return 2 * kept[20000] - kept[10000]
