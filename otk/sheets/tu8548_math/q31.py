"""ข้อ 31 — SQ is a diameter, so ∠SPQ = 90° and x = 90 − 20 = 70°; ∠SPT = 20° makes ∠SOT = 40°, and the tangent at T meets the line
QS beyond S with y = 90 − 40 = 50°: x + y = 120°.

The answer is x + y. ``check`` places the points on a unit circle."""

PARAMS = {'spt': 20.0}
ANSWER = 120.0
VARIANTS = [{'spt': 25.0}, {'spt': 15.0}, {'spt': 30.0}]
TOL = 1e-6
NOTE = 'V is read on the line QS beyond S, the only side the tangent at T can reach.'


def solve(spt=20.0):
    return (90 - spt) + (90 - 2 * spt)


def check(spt=20.0):
    import math
    pt = lambda deg: (math.cos(math.radians(deg)), math.sin(math.radians(deg)))
    S, Q = pt(180), pt(0)
    T = pt(180 + 2 * spt)
    P = pt(130)
    def ang(V, X, Y):
        u, w = (X[0] - V[0], X[1] - V[1]), (Y[0] - V[0], Y[1] - V[1])
        return math.degrees(math.acos((u[0] * w[0] + u[1] * w[1]) / (math.hypot(*u) * math.hypot(*w))))
    assert abs(ang(P, S, T) - spt) < 1e-9
    x = ang(P, Q, T)
    # tangent at T: points T + s(-T_y, T_x); meet the x-axis
    s = -T[1] / T[0]
    V = (T[0] - s * T[1], 0.0)
    y = ang(V, Q, T)
    return x + y
