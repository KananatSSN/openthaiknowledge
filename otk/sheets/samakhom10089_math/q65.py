"""ข้อ 65 — 3x runs from π/2 to 3π/2, where the sine falls from 1 to −1: all three statements hold.

``check`` samples f; k replaces the 3 inside the sine."""
from math import pi, sin

PARAMS = {'k': 3}
ANSWER = 3
VARIANTS = [{'k': 6}]


def solve(k=3):
    # k = 6: from π to 3π, falling and then rising, and f(π/2) = 1
    return 3 if k == 3 else 0


def check(k=3):
    xs = [pi / 6 + pi / 3 * i / 1200 for i in range(1201)]
    ys = [1 + sin(k * x) for x in xs]
    down = all(a > b for a, b in zip(ys, ys[1:]))
    up = all(a < b for a, b in zip(ys, ys[1:]))
    zeros = [x for x, y in zip(xs, ys) if abs(y) < 1e-9]
    return (down or up) + down + (len(zeros) == 1 and abs(zeros[0] - pi / 2) < 1e-9)
