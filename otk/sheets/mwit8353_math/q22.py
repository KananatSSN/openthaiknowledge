"""ข้อ 22 — 1/a₁, …, 1/a₁₀ are in arithmetic progression from 1.4 to 3.4, so their sum is 10·(1.4 + 3.4)/2 = 24.

The answer is the sum. ``check`` builds the ten terms.
"""

from fractions import Fraction

PARAMS = {"first": Fraction(7, 5), "last": Fraction(17, 5), "n": 10}
ANSWER = 24
VARIANTS = [{"n": 5}, {"first": Fraction(1)}, {"last": Fraction(-2), "n": 7}]


def solve(first=Fraction(7, 5), last=Fraction(17, 5), n=10):
    s = n * (first + last) / 2
    return int(s) if s.denominator == 1 else float(s)


def check(first=Fraction(7, 5), last=Fraction(17, 5), n=10):
    d = (last - first) / (n - 1)
    s = sum(first + d * k for k in range(n))
    return int(s) if s.denominator == 1 else float(s)
