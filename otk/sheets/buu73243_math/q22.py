"""ข้อ 19 (digest 22) — y′ + y/t = 2 + t², y(1) = y₁ (y₁ = 2): (ty)′ = 2t + t³, ty = t² + t⁴/4 + C with C = y₁ − 5/4:
y = t + t³/4 + 3/(4t).

The answer is y at t = 2 and 0.5. ``check`` integrates the IVP by RK4 forward and backward from t = 1.
"""

from otk.sheets._shared.calculus import rk4

PARAMS = {"y1": 2.0}
TS = (2.0, 0.5)
VARIANTS = [{"y1": 0.0}, {"y1": 1.25}, {"y1": -3.0}]
TOL = 1e-8


def solve(y1=2.0):
    return tuple(t + t ** 3 / 4 + (y1 - 1.25) / t for t in TS)


def check(y1=2.0):
    return tuple(float(rk4(lambda t, s: [2 + t * t - s[0] / t], 1.0, [y1], t, 4000)[0]) for t in TS)


ANSWER = solve()
