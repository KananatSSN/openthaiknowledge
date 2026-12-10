"""ข้อ 8 — 3 generates Z₁₇*, so the generators are 3^k with gcd(k, 16) = 1; the others are 5, 6, 7, 10, 11, 12, 14.

The answer is the tuple of the other generators. ``solve`` takes 3^k for odd k; ``check`` counts each orbit (ssru72745 ข้อ 16.1).
"""

from math import gcd

from otk.sheets.ssru72745_math.q22 import check as _all

PARAMS = {"p": 17, "g": 3}
ANSWER = (5, 6, 7, 10, 11, 12, 14)
VARIANTS = [{"p": 7, "g": 3}, {"p": 11, "g": 2}, {"p": 13, "g": 2}]


def solve(p=17, g=3):
    return tuple(sorted(pow(g, k, p) for k in range(2, p - 1) if gcd(k, p - 1) == 1))


def check(p=17, g=3):
    return tuple(x for x in _all(p) if x != g)
