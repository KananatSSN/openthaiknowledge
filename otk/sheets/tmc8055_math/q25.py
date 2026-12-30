"""ข้อ 25 — A double root a has 12a² = c and 4a³ − ca = 27, so −8a³ = 27, a = −3/2 and c = 27.

``check`` multiplies out 4(x − a)²(x − b); k is the 27."""
from fractions import Fraction

PARAMS = {'k': 27}
ANSWER = 27
VARIANTS = [{'k': 8}]


def solve(k=27):
    root = next(Fraction(-n, 2) for n in range(1, 50) if n ** 3 == k)
    return 12 * root ** 2


def check(k=27):
    # no x² term: b = −2a, and the constant −4a²b = 8a³ must be −k
    for n in range(-200, 200):
        a = Fraction(n, 4)
        b = -2 * a
        if n and -4 * a * a * b == -k:
            return -4 * (a * a + 2 * a * b)

