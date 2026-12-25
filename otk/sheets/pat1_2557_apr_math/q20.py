"""ข้อ 20 — aₙ → 1/16, and the average of the first n terms tends to the same number: 1 + 256 = 257.

aₙ = n²/(pn² − q). ``check`` averages many terms and removes the 1/n error by comparing two averages."""
from fractions import Fraction

PARAMS = {'p': 16, 'q': 4}
ANSWER = 257
VARIANTS = [{'p': 9, 'q': 1}, {'p': 7, 'q': 3}, {'p': 20}]


def solve(p, q):
    return 1 + p * p


def check(p, q):
    def average(N):
        return sum(n * n / (p * n * n - q) for n in range(1, N + 1)) / N
    r = Fraction(2 * average(20000) - average(10000)).limit_denominator(100)
    return r.numerator ** 2 + r.denominator ** 2
