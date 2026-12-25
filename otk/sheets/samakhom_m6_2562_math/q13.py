"""ข้อ 13 — with N = n + 1 tickets, 1² + 2² + … + N² + … + 1² = N(2N² + 1)/3 of the N⁴ draws fit: (2N² + 1)/3 over N³. a = 2/3, b = 4/3, c = 1.

The number of tickets is n + ``j``. The answer is (a, b, c). ``check`` counts draws for three n and fits the numbers."""
from fractions import Fraction
from itertools import product

PARAMS = {'j': 1}
ANSWER = (Fraction(2, 3), Fraction(4, 3), 1)
VARIANTS = [{'j': 0}, {'j': 2}, {'j': -1}]


def solve(j):
    return Fraction(2, 3), Fraction(4 * j, 3), Fraction(2 * j * j + 1, 3)


def check(j):
    def top(n):
        N = n + j
        good = sum(a + b == c + d for a, b, c, d in product(range(N), repeat=4))
        return Fraction(good, N ** 4) * N ** 3
    u, v, w = top(4), top(5), top(6)
    a = (w - 2 * v + u) / 2
    b = v - u - 9 * a
    return a, b, u - 16 * a - 4 * b
