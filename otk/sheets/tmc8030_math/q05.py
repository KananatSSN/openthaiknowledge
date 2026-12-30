"""ข้อ 5 — b² > 4ac ≥ 4 · 3 · 5 = 60 excludes 7; b = 11 works with a = 3, c = 5.

``check`` searches different odd primes; k is the 4 in the discriminant."""
from itertools import permutations

PARAMS = {'k': 4}
ANSWER = 11
VARIANTS = [{'k': 12}]


def solve(k=4):
    p = [3, 5, 7, 11, 13, 17]
    for b in p:
        a, c = [q for q in p if q != b][:2]
        if b * b > k * a * c:
            return b
    return None


def check(k=4):
    p = [n for n in range(3, 40, 2) if all(n % d for d in range(2, n))]
    return min(b for a, b, c in permutations(p, 3) if b * b > k * a * c)
