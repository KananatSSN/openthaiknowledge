"""ข้อ 35 — the line touches the wave near x = 2nπ + π/2, where aₙ ≈ 1/(2nπ + π/2), so n·aₙ → 1/(2π).

``k`` = 1 is the height of the wave y = k sin x. ``check`` finds the tangent lines for n = 1000 and 2000 and allows for the rest."""
import math

PARAMS = {'k': 1}
ANSWER = 1 / (2 * math.pi)
TOL = 1e-6
VARIANTS = [{'k': 2}, {'k': 5}, {'k': 10}]


def solve(k):
    return k / (2 * math.pi)


def check(k):
    def value(n):
        lo, hi = 2 * n * math.pi, 2 * n * math.pi + math.pi / 2
        for _ in range(100):
            t = (lo + hi) / 2
            lo, hi = (t, hi) if math.sin(t) < t * math.cos(t) else (lo, t)
        return n * k * math.sin(lo) / lo
    return 2 * value(2000) - value(1000)
