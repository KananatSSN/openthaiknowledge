"""ข้อ 4 — 9(x − 1)² + 4(y + 2)² = 36: domain [−1, 3], range [−5, 1].

``check`` looks for the numbers for which the quadratic in the other letter has a root."""
from math import sqrt

PARAMS = {'k': 11}
ANSWER = '-1, 1'
VARIANTS = [{'k': 119}]


def solve(k=11):
    s = k + 25
    a, b = sqrt(s / 9), sqrt(s / 4)
    return f'{max(1 - a, -2 - b):g}, {min(1 + a, -2 + b):g}'


def check(k=11):
    def ok(t):
        in_d = 256 - 16 * (9 * t * t - 18 * t - k) >= -1e-9
        in_r = 324 - 36 * (4 * t * t + 16 * t - k) >= -1e-9
        return in_d and in_r
    v = [t / 8 for t in range(-160, 161) if ok(t / 8)]
    return f'{v[0]:g}, {v[-1]:g}'
