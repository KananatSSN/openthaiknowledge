"""ข้อ 35 — the powers add to 16 − 5k = −4 for k = 4: C(8, 4) · 2⁴.

``check`` multiplies the bracket out eight times."""
from math import comb

PARAMS = {'total': -4}
ANSWER = 1120
VARIANTS = [{'total': 1}, {'total': 6}]


def solve(total=-4):
    k = (16 - total) // 5
    return comb(8, k) * (-2) ** k


def check(total=-4):
    poly = {(0, 0): 1}
    for _ in range(8):
        new = {}
        for (i, j), c in poly.items():
            for (a, b), d in (((1, 1), 1), ((0, -3), -2)):
                new[i + a, j + b] = new.get((i + a, j + b), 0) + c * d
        poly = new
    v, = [c for (i, j), c in poly.items() if i + j == total]
    return v
