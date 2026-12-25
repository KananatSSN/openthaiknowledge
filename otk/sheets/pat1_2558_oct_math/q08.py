"""ข้อ 8 — (b − 2)² = 9(b + 2) gives b = 14. With t = log_a b: 1/t = 1 + 2t, t = ½, so a = b² = 196 and a + b = 210.

The √3 is √k. ``check`` solves each printed equation by bisection."""
import math

PARAMS = {'k': 3}
ANSWER = 210
TOL = 1e-6
VARIANTS = [{'k': 2}, {'k': 5}, {'k': 4}]


def solve(k):
    s = 4 + k * k
    b = (s + math.sqrt(s * s - 4 * (4 - 2 * k * k))) / 2
    return b * b + b


def check(k):
    lg = lambda base, v: math.log(v) / math.log(base)

    def root(g, lo, hi):
        for _ in range(200):
            m = (lo + hi) / 2
            lo, hi = (m, hi) if g(m) < 0 else (lo, m)
        return lo
    base = 7.0                                           # the first equation holds or fails for every a at once
    b = root(lambda b: lg(base, b - 2) - lg(math.sqrt(base), math.sqrt(k)) - lg(base ** 2, b + 2), 2.0001, 1e4)
    a = root(lambda a: lg(b, a) ** 2 * lg(a, b) - 1 - lg(math.sqrt(a), b), 2.0, 1e7)
    return a + b
