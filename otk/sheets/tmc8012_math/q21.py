"""ข้อ 21 — arctan 2 + arctan 3 = 3π/4, with tangent −1; arctan 1/2 + arctan 1/3 = π/4: all but (3) hold.

``check`` evaluates the statements; k is the number of quarters of π claimed in (3)."""
from math import atan, pi, tan

PARAMS = {'k': -1}
ANSWER = 3
VARIANTS = [{'k': 3}]


def solve(k=-1):
    return 3 + (k == 3)


def check(k=-1):
    a, b = atan(2) + atan(3), atan(1 / 2) + atan(1 / 3)
    pairs = ((tan(a), tan(-pi / 4)), (tan(b), tan(pi / 4)), (a, k * pi / 4), (b, pi / 4))
    return sum(abs(p - q) < 1e-9 for p, q in pairs)
