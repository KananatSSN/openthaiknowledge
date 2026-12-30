"""ข้อ 7 — The five primes contain 2, and 3 + 5 + 7 + 13 = 28 is the only choice for the others: N = 2730, with the digit 7.

``check`` lists all sets of five primes; s is the 30. The answer lists the options that occur in N."""
from itertools import combinations
from math import prod

PARAMS = {'s': 30}
ANSWER = (7,)
VARIANTS = [{'s': 28}]


def solve(s=30):
    primes = (3, 5, 7, 11, 13, 17, 19, 23)
    n = [2 * a * b * c * (s - 2 - a - b - c) for a in primes for b in primes for c in primes
         if a < b < c < s - 2 - a - b - c and s - 2 - a - b - c in primes]
    return tuple(d for d in (7, 6, 5, 1) if len(n) == 1 and str(d) in str(n[0]))


def check(s=30):
    primes = [p for p in range(2, s) if all(p % d for d in range(2, p))]
    values = [prod(c) for c in combinations(primes, 5) if sum(c) == s]
    assert len(values) == 1
    digits = set()
    n = values[0]
    while n:
        n, d = divmod(n, 10)
        digits.add(d)
    return tuple(d for d in (7, 6, 5, 1) if d in digits)

