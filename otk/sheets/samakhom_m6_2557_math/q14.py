"""ข้อ 14 — with p = tan α tan β: 1/(1 − p) = 1 + 1/p, so p² + p − 1 = 0 and the sum 1/(1 − p) is ((√5 + 1)/2)².

``k`` = 1 is a factor on the two cotangents. ``check`` takes α = 45°, finds β by bisection and adds the series."""
import math

PARAMS = {'k': 1}
ANSWER = ((math.sqrt(5) + 1) / 2) ** 2
VARIANTS = [{'k': 2}, {'k': 3}, {'k': 0.5}]


def solve(k):
    return 1 / (1 - (math.sqrt(k * k + 4 * k) - k) / 2)


def check(k):
    a = math.pi / 4
    g = lambda b: math.tan(a + b) - math.tan(a) - k / math.tan(a) - math.tan(b) - k / math.tan(b)
    lo, hi = 1e-6, math.pi / 4 - 1e-9
    for _ in range(200):
        b = (lo + hi) / 2
        lo, hi = (b, hi) if g(b) < 0 else (lo, b)
    p, total, term = math.tan(a) * math.tan(lo), 0, 1
    for _ in range(3000):
        total += term
        term *= p
    return total
