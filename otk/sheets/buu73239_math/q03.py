"""ข้อ 3 — y″ = 0: y = C₁x + C₂; y(1) = 2, y′(1/2) = −1 give C₁ = −1, C₂ = 3: y = 3 − x.

The answer is (C₁, C₂). ``check`` shoots: RK4 from x = 1 with y = 2 and the slope chosen so y′(1/2) = −1 (bisection).
"""

from otk.sheets._shared.calculus import rk4

PARAMS = {"y1": 2.0, "d": -1.0}
ANSWER = (-1.0, 3.0)
VARIANTS = [{"y1": 0.0}, {"d": 2.0}, {"y1": -3.0, "d": 0.5}]
TOL = 1e-8


def solve(y1=2.0, d=-1.0):
    return (d, y1 - d)


def check(y1=2.0, d=-1.0):
    def slope_at_half(s):
        return float(rk4(lambda x, v: [v[1], 0.0], 1.0, [y1, s], 0.5, 50)[1])

    lo, hi = -100.0, 100.0
    for _ in range(200):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if slope_at_half(mid) < d else (lo, mid)
    s = (lo + hi) / 2
    y0 = float(rk4(lambda x, v: [v[1], 0.0], 1.0, [y1, s], 0.0, 50)[0])
    return (s, y0)
