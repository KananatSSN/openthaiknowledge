"""ข้อ 30 — the largest sum of A is 36.

``top`` is the 12. A prime p with 2p > top would lie in all three sets (its only multiple is itself), so 7 and 11 are left out. ``solve``
goes through A and C and asks for a B; ``check`` goes through B and C and asks for an A."""
from itertools import combinations

PARAMS = {'top': 12}
ANSWER = 36
VARIANTS = [{'top': 6}, {'top': 8}, {'top': 10}]


def universe(top):
    prime = lambda n: all(n % d for d in range(2, n))
    return [n for n in range(2, top + 1) if not (prime(n) and 2 * n > top)]


def solve(top):
    U = universe(top)
    sets = sorted((c for n in range(len(U) + 1) for c in combinations(U, n)), key=sum, reverse=True)
    for A in sets:
        for C in combinations([c for c in U if any(a ** 3 % (c * c) == 0 for a in A)], len(A)):
            both = set(A) & set(C)
            B = [b for b in U if b not in both and any(c * c % b == 0 for c in C)]
            if len(B) < len(A):
                continue
            if any(all(any(b % a == 0 for b in pick) for a in A) for pick in combinations(B, len(A))):
                return 1 + sum(A)
    return None


def check(top):
    U = universe(top)
    best = 1
    for n in range(1, len(U) + 1):
        for C in combinations(U, n):
            squares = [c * c for c in C]
            for B in combinations([b for b in U if any(s % b == 0 for s in squares)], n):
                both = set(B) & set(C)
                D = [a for a in U if a not in both and any(b % a == 0 for b in B)]
                if len(D) < n or 1 + sum(D[-n:]) <= best:
                    continue
                for A in combinations(D, n):
                    if 1 + sum(A) > best and all(any(a ** 3 % s == 0 for a in A) for s in squares):
                        best = 1 + sum(A)
    return best
