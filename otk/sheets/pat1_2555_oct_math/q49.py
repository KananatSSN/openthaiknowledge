"""ข้อ 49 — aₙ = (n² + n − 1)/n² and bₙ = (n² − n − 1)/n². The top at n is the bottom at n + 1, so the quotient is (n² + n − 1)/1 = 1331, n(n + 1) = 1332 and
n = 36.

1331 is ``v``. ``check`` multiplies the fractions."""
from fractions import Fraction
from math import isqrt

PARAMS = {'v': 1331}
ANSWER = 36
VARIANTS = [{'v': 11}, {'v': 109}, {'v': 5}]


def solve(v):
    n = isqrt(v + 1)
    assert n * n + n - 1 == v
    return n


def check(v):
    q = Fraction(1)
    for n in range(2, 200):
        q *= (1 + Fraction(1, n) - Fraction(1, n * n)) / (1 - Fraction(1, n) - Fraction(1, n * n))
        if q == v:
            return n
    return None
