"""ข้อ 16 — ∠GFE = (180° − 40°)/2 = 70°, and BC ∥ FE makes ∠ABG = ∠GFE = 70°.

``check`` builds the figure with coordinates; g is the 40."""
from cmath import phase
from math import degrees, radians, tan

PARAMS = {'g': 40}
ANSWER = 70
TOL = 1e-09
VARIANTS = [{'g': 50}]


def solve(g=40):
    return (180 - g) / 2


def check(g=40):
    # F = 0 and E = 1
    top = 0.5 + 0.5j / tan(radians(g / 2))                    # G over the middle of FE
    b = 1.6 * top                                              # B on the line FG beyond G
    a = b - 1                                                  # AC is parallel to FE
    return degrees(abs(phase((a - b) / (top - b))))

