"""ข้อ 20 — ทรงกลมรัศมีเพิ่ม q มม./วินาที (q = 2): dV/dt = 4πr²·(q/10) ซม./วินาที = (4/5)πr².

The answer is the coefficient of πr² in cm³/s: 0.8. ``check`` differentiates V(r(t)) numerically.
"""

import math

PARAMS = {"q": 2.0}
ANSWER = 0.8
VARIANTS = [{"q": 1.0}, {"q": 5.0}, {"q": 0.5}]
TOL = 1e-7


def solve(q=2.0):
    return 4 * q / 10


def check(q=2.0):
    r0 = 7.0

    def volume(t):
        return 4 / 3 * math.pi * (r0 + q / 10 * t) ** 3

    h = 1e-4
    return (volume(h) - volume(-h)) / (2 * h) / (math.pi * r0 * r0)
