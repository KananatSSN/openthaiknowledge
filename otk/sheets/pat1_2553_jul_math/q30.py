"""ข้อ 30 — 3·5ᵃ = 5ᵃ + 4 gives 5ᵃ = 2, 3b = 6 + 2 + b gives b = 4, d = 3 and 3·2ᶜ = 2 + 2ᶜ gives c = 0: b + c = 4.

``k`` and ``m`` are the 4 and the lower right 3. ``check`` uses the four equations by bisection."""
import math

PARAMS = {'k': 4, 'm': 3}
ANSWER = 4
VARIANTS = [{'k': 10}, {'m': 5}, {'k': 2, 'm': 17}]


def solve(k, m):
    return (6 + k / 2) / 2 + math.log2((m - 1) / 2)


def check(k, m):
    def root(f):                                          # f is increasing
        lo, hi = -60.0, 60.0
        for _ in range(200):
            t = (lo + hi) / 2
            lo, hi = (t, hi) if f(t) < 0 else (lo, t)
        return lo
    a = root(lambda t: 3 * 5 ** t - 5 ** t - k)
    b = root(lambda t: 3 * t - 6 - (5 ** a + t))
    d = root(lambda t: 3 * t - m - 2 * t)
    c = root(lambda t: 3 * 2 ** t - (d - 1) - 2 ** t)
    return b + c
