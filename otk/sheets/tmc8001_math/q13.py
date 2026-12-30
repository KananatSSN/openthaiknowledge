"""ข้อ 13 — {2}, {3}, {5}, {2, 3}, {2, 5}, {5, 6}, {2, 5, 6}, {2, 3, 6}: eight sets.

``check`` runs through all subsets; A is the set."""
from itertools import combinations

PARAMS = {'A': (2, 5, 6, 3)}
ANSWER = 8
VARIANTS = [{'A': (2, 5, 6, 4)}]


def solve(A=(2, 5, 6, 3)):
    primes = {2, 3, 5, 7, 11, 13, 17, 19}
    return sum(sum(v for k, v in enumerate(A) if mask >> k & 1) in primes for mask in range(1, 2 ** len(A)))


def check(A=(2, 5, 6, 3)):
    def prime(n):
        return n > 1 and all(n % d for d in range(2, n))
    return sum(prime(sum(s)) for n in range(1, len(A) + 1) for s in combinations(A, n))
