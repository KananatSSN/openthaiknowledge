"""ข้อ 2 — A = 8 and (8 + 1)/20.

``check`` takes the light pupils away; n is the 20."""
from fractions import Fraction

PARAMS = {'n': 20}
ANSWER = 45
VARIANTS = [{'n': 25}]


def solve(n=20):
    return Fraction(100 * (n - 1 - 2 - 8), n)


def check(n=20):
    A = next(A for A in range(n) if 1 + 2 + 8 + A + 1 == n)
    return 100 * (A + 1) / n

