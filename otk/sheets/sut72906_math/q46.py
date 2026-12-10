"""ข้อ 46–47 — dy/dx สำหรับ y = √(k − xy) (k = 16): differentiating the equation as printed,
y′ = −(y + xy′)/(2√(k − xy)), so y′ = −y/(2√(k − xy) + x). ข้อ 46 at (0, 1): −1/8.

(0, 1) is not on the curve (at x = 0 it has y = 4, where the slope is −1/2); the key evaluates the formula above at
(0, 1). ``check`` takes G = y − √(k − xy) and y′ = −G_x/G_y by central differences at the same point.
"""

import math

PARAMS = {"k": 16.0, "x0": 0.0, "y0": 1.0}
ANSWER = -0.125
VARIANTS = [{"x0": 6.0, "y0": 2.0}, {"k": 9.0}, {"x0": 1.0, "y0": 2.0}]
TOL = 1e-7
NOTE = ("(0, 1) is not on y = √(16 − xy) (at x = 0 the curve has y = 4, slope −1/2); the key's −1/8 is −y/(2√(16 − xy) + x) "
        "evaluated at (0, 1).")


def solve(k=16.0, x0=0.0, y0=1.0):
    return -y0 / (2 * math.sqrt(k - x0 * y0) + x0)


def check(k=16.0, x0=0.0, y0=1.0):
    def g(x, y):
        return y - math.sqrt(k - x * y)

    h = 1e-6
    gx = (g(x0 + h, y0) - g(x0 - h, y0)) / (2 * h)
    gy = (g(x0, y0 + h) - g(x0, y0 - h)) / (2 * h)
    return -gx / gy
