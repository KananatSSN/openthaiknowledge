"""ข้อ 37 — (sin x − 1)(2 cos x − 1) = 0, but sin x = 1 leaves tan x undefined: x = π/3 and 5π/3, sum 2π.

``check`` scans for sign changes away from the poles; top is the end of the interval in units of π."""
from math import cos, pi, sin, tan

PARAMS = {'top': 2}
ANSWER = 2 * 3.141592653589793
VARIANTS = [{'top': 4}]


def solve(top=2):
    return sum(2 * pi * k + s * pi / 3 for k in range(-1, top) for s in (1, -1) if 0 <= 6 * k + s <= 3 * top)


def check(top=2):
    def f(x):
        return sin(2 * x) + 1 / cos(x) ** 2 - sin(x) - 2 * cos(x) - tan(x) ** 2
    n = 4001
    xs = [top * pi * k / n for k in range(n + 1)]
    total = 0
    for lo, hi in zip(xs, xs[1:]):
        if f(lo) * f(hi) < 0 and abs(cos(lo)) > 0.01:
            up = f(hi) > 0
            for _ in range(60):
                x = (lo + hi) / 2
                lo, hi = (x, hi) if (f(x) < 0) == up else (lo, x)
            total += lo
    return total
