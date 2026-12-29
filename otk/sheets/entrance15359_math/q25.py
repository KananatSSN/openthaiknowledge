"""ข้อ 25 — (ก) is true because gcd(5, 7) = 1, for example m = 3, n = −2; (ข) is the correct negation of both quantifiers and the และ.

``a`` and ``b`` are the coefficients of (ก). The answer lists the true statements. ``check`` searches for m and n, and
compares the negation over every truth table of the two conditions on a 2 × 2 universe."""
from itertools import product
from math import gcd

PARAMS = {'a': 5, 'b': 7}
ANSWER = 'ก, ข'
VARIANTS = [{'a': 6, 'b': 9}]


def solve(a=5, b=7):
    return 'ก, ข' if gcd(a, b) == 1 else 'ข'


def check(a=5, b=7):
    first = any(a * m + b * n == 1 for m in range(-20, 21) for n in range(-20, 21))
    second = True
    for t in product((False, True), repeat=8):      # P(x, y) = t[2x + y], Q(x, y) = t[4 + 2x + y]
        said = all(any(t[2 * x + y] and t[4 + 2 * x + y] for y in (0, 1)) for x in (0, 1))
        denied = any(all(not t[2 * x + y] or not t[4 + 2 * x + y] for y in (0, 1)) for x in (0, 1))
        second = second and denied == (not said)
    return ', '.join(n for n, v in (('ก', first), ('ข', second)) if v) or 'ไม่มี'
