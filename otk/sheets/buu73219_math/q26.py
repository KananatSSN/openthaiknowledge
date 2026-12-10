"""ข้อ 26 — กรวยหงาย สูง H = 6 รัศมีปาก R = 3, น้ำไหลออก Q = 4 ft³/min: at depth h the water is a cone of radius (R/H)h, so
V = π(R/H)²h³/3, dV/dt = π(R/H)²h² dh/dt; at h = 2, dh/dt = −Q/(π(R/H)²h²) = −4/π: the level falls at 4/π ft/min.

The answer is the rate of fall 4/π. ``check`` differences the volume function numerically.
"""

import math

from otk.sheets.buu73217_math._num import deriv

PARAMS = {"q": 4.0, "big_h": 6.0, "big_r": 3.0, "h": 2.0}
ANSWER = 4 / math.pi
VARIANTS = [{"q": 10.0}, {"h": 3.0}, {"big_r": 2.0, "big_h": 8.0}]
TOL = 1e-8


def solve(q=4.0, big_h=6.0, big_r=3.0, h=2.0):
    return q / (math.pi * (big_r / big_h) ** 2 * h * h)


def check(q=4.0, big_h=6.0, big_r=3.0, h=2.0):
    def volume(depth):
        return math.pi * (big_r / big_h * depth) ** 2 * depth / 3

    return q / deriv(volume, h)
