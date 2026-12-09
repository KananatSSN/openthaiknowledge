"""ข้อ 19 — ดอกเบี้ยทบต้นต่อเนื่อง: P e^{rt} with P = 10,000, r = 5%, t = 20: 10000e ≈ 27,182.82 บาท.

The answer is the amount. ``check`` integrates dA/dt = rA with RK4.
"""

import math

from otk.sheets._shared.calculus import rk4

PARAMS = {"p": 10000.0, "r": 0.05, "t": 20.0}
ANSWER = 10000 * math.e
VARIANTS = [{"p": 5000.0}, {"r": 0.03}, {"t": 10.0, "r": 0.08}]
TOL = 1e-9


def solve(p=10000.0, r=0.05, t=20.0):
    return p * math.exp(r * t)


def check(p=10000.0, r=0.05, t=20.0):
    return float(rk4(lambda _, s: [r * s[0]], 0.0, [p], t, steps=2000)[0])
