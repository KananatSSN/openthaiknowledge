"""ข้อ 19 — ∠B = 60° + α − β and ∠C = 60° + β − γ; they are equal, so β = (α + γ)/2.

``check`` builds the figure with coordinates and tests each option; base is the angle at B in degrees (60 makes all three angles equal)."""
from math import atan2, cos, degrees, pi, radians, sin, tan

PARAMS = {'base': 66}
ANSWER = (5,)
VARIANTS = [{'base': 60}]


def solve(base=66):
    good = []
    tests = {1: (2, -1, -1), 2: (-1, 1, 2), 3: (1, 2, -1), 4: (-1, 2, -1), 5: (-1, -1, 2)}
    # coefficients of (γ, α, β); α = β + d and γ = β − d with d = ∠B − 60°
    for k, (g, a, b) in tests.items():
        beta, d = 50, base - 60
        if g * (beta - d) + a * (beta + d) + b * beta == 0:
            good.append(k)
    return tuple(good)


def check(base=66):
    def angle(p, q, r):
        u, v = atan2(p[1] - q[1], p[0] - q[0]), atan2(r[1] - q[1], r[0] - q[0])
        x = abs(u - v) % (2 * pi)
        return degrees(min(x, 2 * pi - x))
    e = (0.0, 0.0)
    f, d = ((cos(radians(t + 10)), sin(radians(t + 10))) for t in (60, 120))
    slope = tan(radians(base))
    b, c = (d[0] - d[1] / slope, 0.0), (f[0] + f[1] / slope, 0.0)
    m = (b[0] + c[0]) / 2
    a = (m, slope * (m - b[0]))
    al, be, ga = angle(a, d, f), angle(b, e, d), angle(c, f, e)
    values = {1: ga - (al + be) / 2, 2: be - (al - ga) / 2, 3: al - (be - ga) / 2, 4: al - (be + ga) / 2, 5: be - (al + ga) / 2}
    return tuple(k for k, v in values.items() if abs(v) < 1e-9)

