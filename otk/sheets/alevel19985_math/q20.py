"""ข้อ 20 — The product is prime for 1 with 2, 3 or 5 in either order: 6 of 36, or 1/6.

``check`` lists the rolls."""
from fractions import Fraction
from itertools import product

PARAMS = {'faces': 6}
ANSWER = Fraction(1, 6)
VARIANTS = [{'faces': 4}, {'faces': 8}, {'faces': 12}]


def solve(faces=6):
    primes = [p for p in (2, 3, 5, 7, 11, 13, 17, 19) if p <= faces]
    return Fraction(2 * len(primes), faces ** 2)


def check(faces=6):
    rolls = list(product(range(1, faces + 1), repeat=2))
    return Fraction(sum(sum(a * b % d == 0 for d in range(1, a * b + 1)) == 2 for a, b in rolls), len(rolls))
