"""ข้อ 7 — count the multiples of 3 and of 5, less those of 15.

``check`` goes through the cards."""
from fractions import Fraction as F

PARAMS = {'n': 100, 'p': 3, 'q': 5}
ANSWER = 0.47
VARIANTS = [{'n': 60}, {'p': 2, 'q': 7}]


def solve(n=100, p=3, q=5):
    return F(n // p + n // q - n // (p * q), n)


def check(n=100, p=3, q=5):
    return F(sum(i % p == 0 or i % q == 0 for i in range(1, n + 1)), n)
