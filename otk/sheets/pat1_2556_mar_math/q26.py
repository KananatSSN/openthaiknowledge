"""ข้อ 26 — C(n, 2) = 10 gives n(A) = 5, C(n, 2) = 6 gives n(B) = 4, and 2^(2^k) = 16 gives n(A ∩ B) = 2: 5 + 4 − 2 = 7.

``pairs`` are the 10 and 6, ``power`` the 16. ``check`` counts subsets of actual sets."""
from itertools import combinations
from math import isqrt, log2

PARAMS = {'pairs': (10, 6), 'power': 16}
ANSWER = 7
VARIANTS = [{'pairs': (15, 6)}, {'power': 4}, {'pairs': (3, 21), 'power': 256}]


def solve(pairs, power):
    size = lambda c: (1 + isqrt(1 + 8 * c)) // 2
    return size(pairs[0]) + size(pairs[1]) - round(log2(log2(power)))


def check(pairs, power):
    size = lambda c: next(n for n in range(2, 30) if len(list(combinations(range(n), 2))) == c)
    a, b = map(size, pairs)

    def subsets(items):
        items = list(items)
        return [frozenset(c) for r in range(len(items) + 1) for c in combinations(items, r)]
    for k in range(1, min(a, b) + 1):
        A, B = set(range(a)), set(range(a - k, a - k + b))
        if k < 4 and len(subsets(subsets(A & B))) == power:
            return len(A | B)
    return None
