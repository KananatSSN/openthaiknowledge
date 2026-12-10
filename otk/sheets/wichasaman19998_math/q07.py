"""ข้อ 7 — Sₙ = n/2 (2(−2) + 2(n − 1)) = n(n − 3) = 130, so n = 13.

The answer is n with Sₙ = total. ``check`` adds terms until it reaches the total."""

import math

PARAMS = {'a': -2, 'd': 2, 'total': 130}
ANSWER = 13
VARIANTS = [{'total': 70}, {'a': 1, 'd': 3, 'total': 145}, {'a': -10, 'd': 4, 'total': 0}]


def solve(a=-2, d=2, total=130):
    # d n² + (2a − d) n − 2·total = 0
    A, B, C = d, 2 * a - d, -2 * total
    n = (-B + math.sqrt(B * B - 4 * A * C)) / (2 * A)
    return round(n)


def check(a=-2, d=2, total=130):
    s, n = 0, 0
    while True:
        s += a + n * d
        n += 1
        if s == total and n > 0:
            return n
        assert n < 10 ** 5
