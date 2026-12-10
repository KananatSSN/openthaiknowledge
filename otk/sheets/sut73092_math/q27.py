"""ข้อ 27–30 — ในจตุภาคที่ 1 ภายนอกวงกลม r = a และภายในวงกลมจุดศูนย์กลาง (0, b) รัศมี b (r = 2b sin θ) (a = b = 1).

ข้อ 27: they meet where a = 2b sin θ: (r, θ) = (a, arcsin(a/2b)) = (1, π/6).
``check`` bisects x² + y² − 2by along the circle of radius a.
"""

import math

PARAMS = {"a": 1.0, "b": 1.0}
ANSWER = (1.0, math.pi / 6)
VARIANTS = [{"b": 2.0}, {"a": math.sqrt(2)}, {"a": 1.5, "b": 1.0}]
TOL = 1e-9


def solve(a=1.0, b=1.0):
    return (a, math.asin(a / (2 * b)))


def check(a=1.0, b=1.0):
    def g(t):
        x, y = a * math.cos(t), a * math.sin(t)
        return x * x + y * y - 2 * b * y

    lo, hi = 0.0, math.pi / 2
    for _ in range(200):
        mid = (lo + hi) / 2
        lo, hi = (lo, mid) if g(lo) * g(mid) <= 0 else (mid, hi)
    t = (lo + hi) / 2
    return (math.hypot(a * math.cos(t), a * math.sin(t)), t)
