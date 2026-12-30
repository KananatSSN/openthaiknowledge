"""ข้อ 24 — 7 times 1, 7, 11, 13, 17, 19, 23.

``check`` lets the four take their cards; n is the number of cards."""
from math import gcd

PARAMS = {'n': 200}
ANSWER = 7
VARIANTS = [{'n': 100}]


def solve(n=200):
    return sum(gcd(k, 30) == 1 for k in range(1, n // 7 + 1))


def check(n=200):
    cards = set(range(1, n + 1))
    for d in (2, 3, 5, 7):
        taken = {c for c in cards if c % d == 0}
        cards -= taken
    return len(taken)

