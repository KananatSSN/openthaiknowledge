"""ข้อ 21 — Products to sums: sin 7x = sin 9x, so sin x = 0 or cos 8x = 0; the largest sum is 15π/16 − π/16 = 7π/8.

``check`` finds the roots by sign changes; m is the 5 in sin 5x, with m + 1 on the right side."""
from math import cos, pi, sin

PARAMS = {'m': 5}
ANSWER = 7 * pi / 8
VARIANTS = [{'m': 3}]


def solve(m=5):
    # sin (m + 2)x = sin (m + 4)x: the roots of cos (m + 3)x are odd multiples of π/(2(m + 3))
    step = pi / (2 * (m + 3))
    return (2 * (m + 3) - 1) * step - step


def check(m=5):
    def g(x):
        return cos(2 * x) * sin(m * x) - sin((m + 1) * x) * cos(3 * x)
    xs = [-pi + 2 * pi * (k + 0.37) / 4001 for k in range(4001)]
    roots = []
    for a, b in zip(xs, xs[1:]):
        if g(a) * g(b) < 0 and b < pi:
            up = g(b) > 0
            for _ in range(60):
                x = (a + b) / 2
                a, b = (a, x) if (g(x) > 0) == up else (x, b)
            if abs(a) > 1e-9:
                roots.append(a)
    return max(r for r in roots if r > 0) + max(r for r in roots if r < 0)
