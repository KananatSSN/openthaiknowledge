"""ข้อ 20 — with X = 4ˣ: (X² + 2)(Y² + 4)(Z² + 8) ≥ 64XYZ, with = only for X² = 2, Y² = 4, Z² = 8. X²Y³Z⁴ = 2·8·64 = 1024.

``e`` holds the 2, 3 and 4 of 2x + 3y + 4z. ``check`` finds the least value of each (t² + c)/t."""
import math

PARAMS = {'e': (2, 3, 4)}
ANSWER = 1024
TOL = 1e-4
VARIANTS = [{'e': (2, 2, 2)}, {'e': (4, 1, 0)}, {'e': (0, 3, 2)}]


def solve(e):
    return math.prod(c ** (k / 2) for c, k in zip((2, 4, 8), e))


def check(e):
    least, value = 1, 1
    for c, k in zip((2, 4, 8), e):
        g = lambda t: (t * t + c) / t
        slope = lambda t: t * t - c
        lo, hi = 0.0, 10.0
        for _ in range(100):
            t = (lo + hi) / 2
            lo, hi = (t, hi) if slope(t) < 0 else (lo, t)
        assert g(lo) < g(lo * 0.99) and g(lo) < g(lo * 1.01)
        least *= g(lo)
        value *= lo ** k
    assert abs(least - 4 ** 3) < 1e-9
    return value
