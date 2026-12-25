"""ข้อ 19 — A = 2·1 + ⅓·3 = 3 and bₙ = 2/n − 2/(n + 1) adds to 2: together 5.

``q`` is the 4 of 4ⁿ. ``check`` adds many terms and allows for the tail."""
from fractions import Fraction

PARAMS = {'q': 4}
ANSWER = 5
TOL = 1e-6
VARIANTS = [{'q': 5}, {'q': 6}, {'q': 10}]


def solve(q):
    return Fraction(4, q - 2) + Fraction(1, q - 3) + 2


def check(q):
    a = sum(2 * (2 / q) ** n + (3 / q) ** n / 3 for n in range(1, 400))
    total, at = 0, {}
    for n in range(1, 20001):
        total += 2 / (n * (n + 1))
        if n in (10000, 20000):
            at[n] = total
    return a + 2 * at[20000] - at[10000]
