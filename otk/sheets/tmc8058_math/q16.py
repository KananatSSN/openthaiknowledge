"""ข้อ 16 — cos θ = ±1/2 gives −π/3, π/3, 2π/3, 4π/3, and 4π/3 − (−π/3) = 5π/3.

``check`` tests multiples of π/12; v is the value of sec²θ."""
from math import cos, pi

PARAMS = {'v': 4}
ANSWER = 5 * pi / 3
VARIANTS = [{'v': 2}]


def solve(v=4):
    # ends −t and π + t with cos t = 1/√v
    t = {4: pi / 3, 2: pi / 4}[v]
    return pi + 2 * t


def check(v=4):
    A = [k * pi / 12 for k in range(-6, 19) if abs(cos(k * pi / 12)) > 1e-9 and abs(1 / cos(k * pi / 12) ** 2 - v) < 1e-9]
    return max(A) - min(A)
