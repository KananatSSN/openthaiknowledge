"""ข้อ 15 — AB ∥ CE, ∠AEB = 90°, ∠AED = a, ∠ABE = 2a and ∠BAE = ∠DAE: ∠BAE = a (alternate angles), so a + 2a + 90° = 180°, a = 30°; in ADE,
∠ADE = 180° − 60° = 120°, so ∠ADC = 60° and the reflex angle is 300°.

The answer is the reflex ∠ADC. ``solve`` uses the angle sums; ``check`` builds the figure in coordinates (E at the origin) and measures.
"""

import math

PARAMS = {"k": 2, "right": 90.0}
ANSWER = 300.0
VARIANTS = [{"k": 3}, {"k": 1}, {"right": 100.0}]
TOL = 1e-6


def solve(k=2, right=90.0):
    a = (180 - right) / (1 + k)
    return 360 - (180 - (180 - 2 * a))


def check(k=2, right=90.0):
    a = (180 - right) / (1 + k)
    E = (0.0, 0.0)
    A = (-math.cos(math.radians(a)) * 10, math.sin(math.radians(a)) * 10)      # ∠AED = a with D to the left of E
    # D on the line through E (y = 0) with ∠DAE = a
    t = math.radians(a)
    lo, hi = -100.0, 0.0
    for _ in range(200):
        x = (lo + hi) / 2
        u, v = (x - A[0], -A[1]), (E[0] - A[0], E[1] - A[1])
        ang = math.degrees(math.acos((u[0] * v[0] + u[1] * v[1]) / (math.hypot(*u) * math.hypot(*v))))
        lo, hi = (x, hi) if ang > math.degrees(t) else (lo, x)
    D = (lo, 0.0)
    u, v = (A[0] - D[0], A[1] - D[1]), (-1.0, 0.0)                              # D→A and D→C (C to the left)
    adc = math.degrees(math.acos((u[0] * v[0] + u[1] * v[1]) / math.hypot(*u)))
    return 360 - adc
