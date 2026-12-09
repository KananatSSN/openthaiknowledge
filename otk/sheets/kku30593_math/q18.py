"""ข้อ 18 — tan θ = −15/8 with θ in [0°, 180°] puts θ in quadrant II: sin θ = 15/17, cos θ = −8/17, so sin θ + cos θ = 7/17.

The answer is the sum. ``solve`` uses the 8-15-17 triangle; ``check`` uses atan."""

PARAMS = {'t': (-15, 8)}
ANSWER = 7 / 17
VARIANTS = [{'t': (-3, 4)}, {'t': (-5, 12)}, {'t': (7, 24)}]
TOL = 1e-12


def solve(t=(-15, 8)):
    import math
    p, q = t
    h = math.hypot(p, q)
    s, c = abs(p) / h, (q / h if p > 0 else -q / h)
    return s + c


def check(t=(-15, 8)):
    import math
    th = math.atan(t[0] / t[1])
    if th < 0:
        th += math.pi
    return math.sin(th) + math.cos(th)
