"""ข้อ 34 — Turning the ring, only the distance between the 2 white parts counts: 1, 2, 3 or 4.

``check`` lists the paintings and joins those that turn into each other."""
from itertools import combinations
from math import comb, gcd

PARAMS = {'white': 2}
ANSWER = 4
VARIANTS = [{'white': 3}]


def solve(white=2):
    s = 0                                       # Burnside's count over the 8 turns
    for r in range(8):
        n = gcd(r, 8) or 8
        s += comb(n, white * n // 8) if white * n % 8 == 0 else 0
    return s // 8


def check(white=2):
    return len({min(tuple(sorted((x + r) % 8 for x in c)) for r in range(8)) for c in combinations(range(8), white)})
