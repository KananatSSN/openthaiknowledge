"""ข้อ 25 — Each factor is (n² + n + 1)/(n² − n + 1), so the product is 10101/3 = 3367.

``check`` multiplies the fractions; last is the 100."""
from fractions import Fraction

PARAMS = {'last': 100}
ANSWER = 3367
VARIANTS = [{'last': 51}]


def solve(last=100):
    return Fraction(last * last + last + 1, 3)


def check(last=100):
    v = Fraction(1)
    for n in range(2, last + 1):
        v *= 1 + Fraction(2 * n, n * n - n + 1)
    return v

