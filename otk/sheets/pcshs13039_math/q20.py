"""ข้อ 2.5 — 132 = 2²·3·11, so a/132 terminates exactly when 33 divides a: a = 33.

The answer is the least a. ``check`` tries each a."""

from fractions import Fraction

PARAMS = {'d': 132}
ANSWER = 33
VARIANTS = [{'d': 120}, {'d': 350}, {'d': 77}]


def solve(d=132):
    k = d
    for p in (2, 5):
        while k % p == 0:
            k //= p
    return k


def check(d=132):
    for a in range(1, 10 ** 6):
        q = Fraction(a, d).denominator
        for p in (2, 5):
            while q % p == 0:
                q //= p
        if q == 1:
            return a
    return None
