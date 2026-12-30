"""ข้อ 3 — Multiplying by x − 1 gives x⁴ − 1 = 1, so x⁴ = 2 and the value is 8 + 4 + 2 + 1 = 15.

``check`` finds x numerically; k is the 1 above x − 1."""
PARAMS = {'k': 1}
ANSWER = 15
TOL = 1e-6
VARIANTS = [{'k': 2}]


def solve(k=1):
    t = 1 + k
    return t ** 3 + t ** 2 + t + 1


def check(k=1):
    lo, hi = 1.0001, 5.0
    for _ in range(100):
        x = (lo + hi) / 2
        lo, hi = (x, hi) if x ** 3 + x ** 2 + x + 1 < k / (x - 1) else (lo, x)
    return x ** 12 + x ** 8 + x ** 4 + 1

