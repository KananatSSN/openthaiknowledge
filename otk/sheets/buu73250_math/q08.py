"""ข้อ 8 — eʳˣ และ x eʳˣ (r = 1) อิสระเชิงเส้นหรือไม่: W = e^{2rx} ≠ 0, so yes. The answer is (independent?, W(0)) = (True, 1).

``check`` takes the Wronskian with numeric derivatives at several points.
"""

import math

PARAMS = {"r": 1.0}
ANSWER = (True, 1.0)
VARIANTS = [{"r": 2.0}, {"r": -1.0}, {"r": 0.5}]
TOL = 1e-6


def solve(r=1.0):
    w0 = 1.0  # W = e^{rx}(e^{rx} + r x e^{rx}) − r e^{rx}·x e^{rx} = e^{2rx}
    return (True, w0)


def check(r=1.0):
    h = 1e-6

    def y1(x):
        return math.exp(r * x)

    def y2(x):
        return x * math.exp(r * x)

    def w(x):
        d1 = (y1(x + h) - y1(x - h)) / (2 * h)
        d2 = (y2(x + h) - y2(x - h)) / (2 * h)
        return y1(x) * d2 - d1 * y2(x)

    return (all(abs(w(x)) > 1e-9 for x in (-1.0, 0.0, 0.7)), w(0.0))
