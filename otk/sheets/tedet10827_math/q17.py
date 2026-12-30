"""ข้อ 17 — 30 − (−15).

``check`` multiplies all choices; v lists the numbers."""
from fractions import Fraction
from itertools import combinations
from math import prod

PARAMS = {'v': (3, -5, 1, -2)}
ANSWER = 45
VARIANTS = [{'v': (3, -5, 1, -4)}]


def solve(v=(3, -5, 1, -2)):
    whole = prod(v)
    p = [Fraction(whole, x) for x in v]          # leave one number out
    return max(p) - min(p)


def check(v=(3, -5, 1, -2)):
    p = [a * b * c for a, b, c in combinations(v, 3)]
    return max(p) - min(p)

