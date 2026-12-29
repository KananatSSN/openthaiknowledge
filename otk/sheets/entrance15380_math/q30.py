"""ข้อ 30 — 5 first balls and 3 second ones, less the pair (15, 15).

``check`` lists the ordered pairs."""
from itertools import permutations

PARAMS = {'n': 15, 'p': 3, 'q': 5}
ANSWER = 14
VARIANTS = [{'n': 20}, {'p': 4}]


def solve(n=15, p=3, q=5):
    return (n // p) * (n // q) - n // (p * q)


def check(n=15, p=3, q=5):
    return sum(a % p == 0 and b % q == 0 for a, b in permutations(range(1, n + 1), 2))
