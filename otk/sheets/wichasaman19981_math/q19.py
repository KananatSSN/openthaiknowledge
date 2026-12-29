"""ข้อ 19 — P(sum > 10) = 3/36 = 1/12, so two successes in nine throws have C(9, 2)(1/12)²(11/12)⁷.

``check`` builds the distribution throw by throw from the 36 outcomes."""
import math
from fractions import Fraction
from itertools import product

PARAMS = {'n': 9, 'k': 2, 'over': 10}
ANSWER = 36 * Fraction(1, 12) ** 2 * Fraction(11, 12) ** 7
VARIANTS = [{'over': 9}, {'k': 3}, {'n': 5, 'k': 1, 'over': 7}]


def solve(n=9, k=2, over=10):
    m = 12 - over                                # sums over+1 … 12 come up m, …, 2, 1 ways
    p = Fraction(m * (m + 1) // 2, 36)
    return math.comb(n, k) * p ** k * (1 - p) ** (n - k)


def check(n=9, k=2, over=10):
    hits = sum(a + b > over for a, b in product(range(1, 7), repeat=2))
    ways = [1] + [0] * n
    for _ in range(n):
        ways = [ways[j] * (36 - hits) + (ways[j - 1] * hits if j else 0) for j in range(n + 1)]
    return Fraction(ways[k], 36 ** n)
