"""ข้อ 22 — DO = 2R, so the tangent makes ∠COD = 60°; C = (−R/2, R√3/2) and E = (R/2, R√3/2), so [BCE] = ½·R·(R√3/2) = R²√3/4 =
15√3/π gives R² = 60/π and the circle's area πR² = 60.

The answer is the circle's area for [BCE] = k√3/π and DA = AB/2. ``check`` builds the tangent from D numerically."""

PARAMS = {'k': 15}
ANSWER = 60
VARIANTS = [{'k': 3}, {'k': 25}, {'k': 1}]
TOL = 1e-9


def solve(k=15):
    return 4 * k


def check(k=15):
    import math
    R = 1.0
    D = (-2 * R, 0.0)
    # tangent point C on the upper half: OC ⊥ DC
    lo, hi = math.pi / 2, math.pi
    f = lambda th: (R * math.cos(th) - D[0]) * math.cos(th) + (R * math.sin(th) - D[1]) * math.sin(th)
    for _ in range(200):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if f(lo) * f(m) > 0 else (lo, m)
    C = (R * math.cos(lo), R * math.sin(lo))
    E = (-C[0], C[1])
    B = (R, 0.0)
    unit_area = abs((C[0] - B[0]) * (E[1] - B[1]) - (E[0] - B[0]) * (C[1] - B[1])) / 2
    R2 = k * math.sqrt(3) / math.pi / unit_area
    v = math.pi * R2
    return int(round(v)) if abs(v - round(v)) < 1e-6 else v
