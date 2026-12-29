"""ข้อ 25 — y = x⁵ + x³ − 2x² + c, and −c = c − 4.

``check`` adds the slope up from 0 on both sides and tries c."""
PARAMS = {'k': 4}                               # … − kx
ANSWER = 2
TOL = 1e-6
VARIANTS = [{'k': 2}, {'k': 6}]


def solve(k=4):
    return k / 2


def check(k=4):
    def rise(end):
        n = 2000
        h = end / n
        return sum(5 * x ** 4 + 3 * x * x - k * x for x in ((i + 0.5) * h for i in range(n))) * h
    return -(rise(1) + rise(-1)) / 2            # −(y₀ + p) = y₀ + q
