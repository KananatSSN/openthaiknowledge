"""ข้อ 3 — All but 10/15 and 36/72.

``check`` looks for a common divisor; f lists numerator and denominator."""
from math import gcd

PARAMS = {'f': ((1, 3), (4, 7), (10, 15), (15, 28), (36, 72), (23, 150))}
ANSWER = 4
VARIANTS = [{'f': ((1, 3), (4, 7), (10, 15), (15, 27), (36, 72), (23, 150))}]


def solve(f=((1, 3), (4, 7), (10, 15), (15, 28), (36, 72), (23, 150))):
    return sum(gcd(n, d) == 1 for n, d in f)


def check(f=((1, 3), (4, 7), (10, 15), (15, 28), (36, 72), (23, 150))):
    return sum(all(n % k or d % k for k in range(2, n + 1)) for n, d in f)

