"""ข้อ 2 — times z³: z⁶ − z⁵ − z + 1 = (z⁵ − 1)(z − 1), whose roots are the 5 fifth roots of 1.

``p`` and ``q`` are the powers 3 and 2. ``check`` counts different roots with the common factor of the polynomial and its derivative."""
from fractions import Fraction
from math import gcd

PARAMS = {'p': 3, 'q': 2}
ANSWER = 5
VARIANTS = [{'p': 4}, {'p': 5, 'q': 1}, {'p': 7, 'q': 4}]


def solve(p, q):
    return (p + q) + (p - q) - gcd(p + q, p - q)


def check(p, q):
    f = [Fraction(0)] * (2 * p + 1)
    for e, c in ((2 * p, 1), (0, 1), (p + q, -1), (p - q, -1)):
        f[2 * p - e] += c
    a, b = f, [c * (2 * p - i) for i, c in enumerate(f[:-1])]
    while b:
        while len(a) >= len(b):
            k = a[0] / b[0]
            a = [x - k * y for x, y in zip(a, b + [0] * (len(a) - len(b)))][1:]
        while a and a[0] == 0:
            a = a[1:]
        a, b = b, a
    return 2 * p - (len(a) - 1)
