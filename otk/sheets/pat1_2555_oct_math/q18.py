"""ข้อ 18 — sin(nπ − π/2) = −cos nπ, so aₙ = −2(−1)ⁿ, bₙ = 3 and aₙ/bₙ = (2/3)·(−1)ⁿ⁺¹. The n-th power is (2/3)ⁿ for every n: odd n have a
positive base, even n an even power. The sum is 2.

6 is ``k``. ``check`` adds the terms as printed."""
import math
from fractions import Fraction

PARAMS = {'k': 6}
ANSWER = 2
VARIANTS = [{'k': 8}, {'k': 12}, {'k': 5}]


def solve(k):
    r = Fraction(4, k)
    return r / (1 - r)


def check(k):
    p = math.pi
    a = lambda n: math.sin(n * p - p / 2) - math.cos(n * p)
    b = lambda n: k * math.cos(2 * n * p - p / 3)
    return sum((a(n) / b(n)) ** n for n in range(1, 200))
