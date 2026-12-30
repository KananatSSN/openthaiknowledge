"""ข้อ 5 — For 0 < x ≤ 1: x ≤ √x ≤ 1 ≤ 1/√x ≤ 1/x.

``check`` tests the options on many x; big = True takes x ≥ 1."""
from math import sqrt

PARAMS = {'big': False}
ANSWER = 'x ≤ √x ≤ 1 ≤ 1/√x ≤ 1/x'
VARIANTS = [{'big': True}]


def solve(big=False):
    return '1/x ≤ 1/√x ≤ 1 ≤ √x ≤ x' if big else 'x ≤ √x ≤ 1 ≤ 1/√x ≤ 1/x'


def check(big=False):
    options = ('√x x 1 1/x 1/√x', '√x x 1 1/√x 1/x', 'x √x 1 1/√x 1/x', 'x √x 1 1/x 1/√x', '1/x 1/√x 1 √x x')
    good = []
    for o in options:
        ok = True
        for k in range(1, 41):
            x = 40 / k if big else k / 40
            v = {'x': x, '√x': sqrt(x), '1': 1, '1/x': 1 / x, '1/√x': 1 / sqrt(x)}
            row = [v[n] for n in o.split()]
            ok = ok and all(a <= b + 1e-12 for a, b in zip(row, row[1:]))
        if ok:
            good.append(' ≤ '.join(o.split()))
    return ', '.join(good)
