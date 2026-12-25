"""ข้อ 9 — 6!/2³ = 90 good ways of the 15³ = 3375, so p = 2/75 and 900p = 24.

``n`` kinds come ``k`` to a packet, in n/k packets. ``check`` lists the packets."""
from fractions import Fraction
from itertools import combinations, product
from math import comb, factorial

PARAMS = {'n': 6, 'k': 2}
ANSWER = 24
VARIANTS = [{'n': 4}, {'k': 3}, {'n': 5, 'k': 1}]


def solve(n, k):
    m = n // k
    return 900 * Fraction(factorial(n), factorial(k) ** m * comb(n, k) ** m)


def check(n, k):
    packets = [sum(1 << i for i in c) for c in combinations(range(n), k)]
    good = total = 0
    for draw in product(packets, repeat=n // k):
        seen = 0
        for p in draw:
            seen |= p
        good += seen == 2 ** n - 1
        total += 1
    return Fraction(900 * good, total)
