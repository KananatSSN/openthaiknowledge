"""ข้อ 1 — the terms are C(8, r)(−2)ʳx^(16 − 3r); r = 3 gives 56·(−8) = −448.

``n``, ``c`` and ``power`` are the 8, 2 and 7. ``check`` multiplies out."""
from math import comb

PARAMS = {'n': 8, 'c': 2, 'power': 7}
ANSWER = -448
VARIANTS = [{'power': 4}, {'n': 5, 'c': 3, 'power': 1}, {'power': 6}]


def solve(n, c, power):
    r, rest = divmod(2 * n - power, 3)
    return comb(n, r) * (-c) ** r if rest == 0 else 0


def check(n, c, power):
    poly = {0: 1}
    for _ in range(n):
        new = {}
        for e, v in poly.items():
            new[e + 2] = new.get(e + 2, 0) + v
            new[e - 1] = new.get(e - 1, 0) - c * v
        poly = new
    return poly.get(power, 0)
