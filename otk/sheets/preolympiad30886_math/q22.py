"""ข้อ 22 — 33 + 11 + 3 + 1 = 48 factors of 3 in 100!.

The exponent of the prime p in n!. ``check`` divides the factorial itself."""
import math

PARAMS = {'n': 100, 'p': 3}
ANSWER = 48
VARIANTS = [{'p': 5}, {'n': 50}, {'n': 80, 'p': 7}]


def solve(n=100, p=3):
    total = 0
    while n:
        n //= p
        total += n
    return total


def check(n=100, p=3):
    f, k = math.factorial(n), 0
    while f % p == 0:
        f, k = f // p, k + 1
    return k
