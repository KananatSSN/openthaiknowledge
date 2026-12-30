"""ข้อ 127 — 30 = 2 · 3 · 5 divisors with the primes 2, 3, 5 all present: the exponents are 1, 2, 4 in some order, six numbers.

``check`` counts divisors of the multiples of 30; d is the number of divisors."""
from itertools import permutations

PARAMS = {'d': 30}
ANSWER = (720, 1200, 1620, 4050, 7500, 11250)
VARIANTS = [{'d': 12}]


def solve(d=30):
    parts = {30: (2, 3, 5), 12: (2, 2, 3)}[d]
    return tuple(sorted({2 ** (a - 1) * 3 ** (b - 1) * 5 ** (c - 1) for a, b, c in permutations(parts)}))


def check(d=30):
    top = 2 * 3 * 5 ** 5
    count = [0] * (top + 1)
    for k in range(1, top + 1):
        for m in range(k, top + 1, k):
            count[m] += 1
    return tuple(n for n in range(30, top + 1, 30) if count[n] == d)
