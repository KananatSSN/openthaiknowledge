"""ข้อ 4 — the roots come closer and closer to the lines x = nπ + π/2, which are π apart.

``m`` = 1 is a factor: tan(mx) = x. ``check`` finds two far roots."""
import math

PARAMS = {'m': 1}
ANSWER = math.pi
TOL = 1e-5
VARIANTS = [{'m': 2}, {'m': 3}, {'m': 0.5}]


def solve(m):
    return math.pi / m


def check(m):
    def root(n):
        lo, hi = n * math.pi / m, (n + 0.5) * math.pi / m
        for _ in range(80):
            x = (lo + hi) / 2
            lo, hi = (x, hi) if math.sin(m * x - n * math.pi) < x * math.cos(m * x - n * math.pi) else (lo, x)
        return lo
    return root(3001) - root(3000)
