"""ข้อ 26 — 4 members go to different ones of 6 pairs: 6 · 5 · 4 · 3.

``check`` goes through all functions."""
from itertools import product
from math import perm

PARAMS = {'A': (1, 2, 3), 'B': (3, 4)}
ANSWER = 360
VARIANTS = [{'B': (2, 3)}, {'A': (1, 3)}]


def solve(A=(1, 2, 3), B=(3, 4)):
    return perm(len(A) * len(B), len(set(A) | set(B)))


def check(A=(1, 2, 3), B=(3, 4)):
    pairs = [(a, b) for a in A for b in B]
    n = len(set(A) | set(B))
    return sum(len(set(f)) == n for f in product(pairs, repeat=n))
