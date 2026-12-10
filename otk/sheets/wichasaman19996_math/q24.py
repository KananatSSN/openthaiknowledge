"""ข้อ 24 — the mean of an arithmetic run is the mean of its ends: (3 + 255)/2 = 129.

The answer is the mean of a₁, …, a_n. ``check`` builds the terms and averages them."""

from fractions import Fraction

PARAMS = {'first': 3, 'last': 255, 'n': 100}
ANSWER = 129
VARIANTS = [{'last': 300}, {'n': 7, 'first': 1, 'last': 19}, {'first': -40, 'last': 59}]


def solve(first=3, last=255, n=100):
    return Fraction(first + last, 2)


def check(first=3, last=255, n=100):
    d = Fraction(last - first, n - 1)
    return sum(first + i * d for i in range(n)) / n
