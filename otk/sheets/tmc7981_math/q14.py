"""ข้อ 14 — a + b + c + d = 3 with a ≥ 1: C(5, 3) = 10 polynomials.

``check`` tries all coefficients; s is f(1)."""
from math import comb

PARAMS = {'s': 3}
ANSWER = 10
VARIANTS = [{'s': 5}]


def solve(s=3):
    return comb(s + 2, 3)


def check(s=3):
    return sum(a + b + c + d == s for a in range(1, s + 1) for b in range(s + 1) for c in range(s + 1) for d in range(s + 1))
