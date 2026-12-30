"""ข้อ 12 — 13 · 13 greetings and 2 · 78 handshakes.

``check`` goes through all pairs of guests; n is the number of couples."""
from itertools import combinations

PARAMS = {'n': 13}
ANSWER = 13
VARIANTS = [{'n': 16}]


def solve(n=13):
    return n * n - 2 * (n * (n - 1) // 2)


def check(n=13):
    guests = [(k, s) for k in range(n) for s in 'mw']
    greet = sum(a[1] != b[1] for a, b in combinations(guests, 2))
    shake = sum(a[1] == b[1] for a, b in combinations(guests, 2))
    return greet - shake

