"""ข้อ 7 — f(√x − 1) = x makes f(t) = (t + 1)², so f′(t) = 2(t + 1) and f′(1) = 4.

The answer is f′(a) when f(√x − s) = x. ``check`` uses the inverse rule dx/dt = 1/(dt/dx) = 2√x."""

import math

PARAMS = {'s': 1, 'a': 1}
ANSWER = 4
VARIANTS = [{'a': 3}, {'s': 2}, {'s': -1, 'a': 5}]


def solve(s=1, a=1):
    return 2 * (a + s)


def check(s=1, a=1):
    x = (a + s) ** 2                       # the x with √x − s = a
    dt_dx = 1 / (2 * math.sqrt(x))
    return 1 / dt_dx
