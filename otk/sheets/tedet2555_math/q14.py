"""ข้อ 14 — 4A = B + 25 and 5A − 50 = B + 12.

``check`` tries every fraction; k is the 25."""
from math import gcd

PARAMS = {'k': 25}
ANSWER = 160
VARIANTS = [{'k': 21}]


def solve(k=25):
    A = 62 - k
    return A + 4 * A - k


def check(k=25):
    out = [A + B for A in range(1, 200) for B in range(1, 800) if 4 * A == B + k and 5 * (A - 10) == B + 12 and gcd(A, B) == 1]
    return out[0] if len(out) == 1 else None

