"""ข้อ 20 — a = 3444, so b = 444.

``check`` goes through the multiples of 12; m is the 1,000."""
from fractions import Fraction
from itertools import product

PARAMS = {'m': 1000}
ANSWER = 447
VARIANTS = [{'m': 100}]


def solve(m=1000):
    a = next(n for k in range(2, 8) for n in sorted(int(''.join(d)) for d in product('34', repeat=k)) if n % 12 == 0 and len(set(str(n))) == 2)
    return a % m + a // m


def check(m=1000):
    a = 12
    while set(str(a)) != {'3', '4'}:
        a += 12
    b = a
    while b >= m:
        b -= m
    return b + Fraction(a - b, m)

