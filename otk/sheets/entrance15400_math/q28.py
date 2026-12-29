"""ข้อ 28 — x = 8 solves 3. The left side is at most 1 in 1 and at least √12 in 2; 4 leads to x = 4, where 1 is not −1.

``check`` looks for a zero or a change of sign."""
from math import sqrt

PARAMS = {'k': 2}                               # the right-hand side of 1, 2 and 3
ANSWER = '3'
VARIANTS = [{'k': 4}]


def solve(k=2):
    return '3' if k * k < 12 else '2, 3'


def check(k=2):
    F = ((0, lambda x: sqrt(x + 1) - sqrt(x) - k), (0, lambda x: sqrt(x + 12) + sqrt(x) - k),
         (8, lambda x: sqrt(x - 4) + sqrt(x - 8) - k), (3, lambda x: sqrt(x - 3) - sqrt(x) + 3))
    ok = []
    for i, (start, f) in enumerate(F, 1):
        v = [f(start + j / 16) for j in range(20000)]
        if any(abs(a) < 1e-12 or a * b < 0 for a, b in zip(v, v[1:])):
            ok.append(str(i))
    return ', '.join(ok)
