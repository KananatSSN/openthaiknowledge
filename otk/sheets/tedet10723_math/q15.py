"""ข้อ 15 — The cutting is Euclid's algorithm: gcd(2002, 847) = 77.

``check`` cuts step by step; w is the 847."""
from math import gcd

PARAMS = {'w': 847}
ANSWER = 77
VARIANTS = [{'w': 819}]


def solve(w=847):
    return gcd(2002, w)


def check(w=847):
    a, b = 2002, w
    while a != b:
        a, b = max(a, b) - min(a, b), min(a, b)
    return a

