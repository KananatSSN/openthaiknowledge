"""ข้อ 1 — the constant term of (tan x + k cot x)ⁿ is C(n, n/2) k^(n/2), because tan x · cot x = 1.

``check`` multiplies the power out term by term."""
from math import comb

PARAMS = {'k': -2, 'n': 8}
ANSWER = 1120
VARIANTS = [{'k': 3, 'n': 4}, {'k': -1, 'n': 6}, {'n': 7}]


def solve(k=-2, n=8):
    return comb(n, n // 2) * k ** (n // 2) if n % 2 == 0 else 0


def check(k=-2, n=8):
    terms = {0: 1}                      # power of tan x -> coefficient
    for _ in range(n):
        new = {}
        for p, c in terms.items():
            new[p + 1] = new.get(p + 1, 0) + c
            new[p - 1] = new.get(p - 1, 0) + c * k
        terms = new
    return terms.get(0, 0)
