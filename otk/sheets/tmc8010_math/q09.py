"""ข้อ 9 — 2 and 5 are among the primes and the two others have a product that ends in 9: 3 · 13, so the sum is 23.

``check`` searches the primes below 60; e is the ending 90."""
from itertools import combinations

PARAMS = {'e': 90}
ANSWER = 23
VARIANTS = [{'e': 70}]


def solve(e=90):
    p = [n for n in range(3, 60) if all(n % d for d in range(2, n)) and n != 5]
    return 7 + min(a + b for a in p for b in p if a < b and a * b % 10 == e // 10)


def check(e=90):
    p = [n for n in range(2, 60) if all(n % d for d in range(2, n))]
    return min(sum(c) for c in combinations(p, 4) if c[0] * c[1] * c[2] * c[3] % 100 == e)
