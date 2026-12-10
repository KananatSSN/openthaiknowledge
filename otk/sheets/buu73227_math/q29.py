"""ข้อ 29 — บันได L = 13 ft, ปลายล่างไถลออก v = 1/6 ft/s, ปลายบนสูง h = 12: x = √(L² − h²) = 5, cos θ = x/L, so
−sin θ θ′ = v/L, θ′ = −v/h = −1/72 rad/s.

The answer is −1/72. ``check`` differences θ(t) = arccos((x₀ + v t)/L) at t = 0.
"""

import math

from otk.sheets.buu73217_math._num import deriv

PARAMS = {"L": 13.0, "v": 1 / 6, "h": 12.0}
ANSWER = -1 / 72
VARIANTS = [{"v": 0.5}, {"h": 5.0}, {"L": 10.0, "h": 8.0}]
TOL = 1e-8


def solve(L=13.0, v=1 / 6, h=12.0):
    return -v / h


def check(L=13.0, v=1 / 6, h=12.0):
    x0 = math.sqrt(L * L - h * h)
    return deriv(lambda t: math.acos((x0 + v * t) / L), 0.0)
