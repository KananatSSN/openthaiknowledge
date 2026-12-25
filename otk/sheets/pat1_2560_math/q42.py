"""ข้อ 42 — 2(1 − c²) = 3c gives cos θ = ½. The first product is 1 and tan θ sin 2θ = 2 sin² θ = 3/2, so the value is 2.5.

The equation is 2 sin² θ = m cos θ. ``check`` bisects for θ and evaluates the printed expression."""
import math

PARAMS = {'m': 3}
ANSWER = 2.5
VARIANTS = [{'m': 1}, {'m': 2}, {'m': 5}]


def solve(m):
    return 1 + m * (math.sqrt(m * m + 16) - m) / 4


def check(m):
    lo, hi = 0.0, math.pi / 2
    for _ in range(100):
        t = (lo + hi) / 2
        lo, hi = (t, hi) if 2 * math.sin(t) ** 2 < m * math.cos(t) else (lo, t)
    t = lo
    return math.cos(t) ** 2 / math.sin(math.pi / 2 - t) ** 2 + math.tan(t) * math.sin(2 * t)
