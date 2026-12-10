"""ข้อ 21 — dV/dt ที่ r = 30 ซม.: 4π·900·0.2 = 720π. The answer is the coefficient of π: 720. ข้อ 20's rate."""

import math

PARAMS = {"q": 2.0, "r": 30.0}
ANSWER = 720.0
VARIANTS = [{"q": 1.0}, {"r": 10.0}, {"q": 5.0, "r": 3.0}]
TOL = 1e-7


def solve(q=2.0, r=30.0):
    return 4 * r * r * q / 10


def check(q=2.0, r=30.0):
    def volume(t):
        return 4 / 3 * math.pi * (r + q / 10 * t) ** 3

    h = 1e-4
    return (volume(h) - volume(-h)) / (2 * h) / math.pi
