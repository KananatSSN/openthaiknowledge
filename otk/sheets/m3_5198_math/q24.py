"""ข้อ 24 — the same figure as ข้อ 22: arc CD = 2·30° = 60°, so x = ∠AOD = 180° − 60° = 120° (option 2).

The answer is x for ∠CBD. ``check`` places C at 0°, A at 180° and D below."""

PARAMS = {'cbd': 30}
ANSWER = 120
VARIANTS = [{'cbd': 20}, {'cbd': 45}, {'cbd': 10}]
TOL = 1e-2


def solve(cbd=30):
    return 180 - 2 * cbd


def check(cbd=30):
    import math
    P = lambda t: (math.cos(math.radians(t)), math.sin(math.radians(t)))
    def ang(V, X, Y):
        u, w = (X[0] - V[0], X[1] - V[1]), (Y[0] - V[0], Y[1] - V[1])
        return math.degrees(math.acos((u[0] * w[0] + u[1] * w[1]) / (math.hypot(*u) * math.hypot(*w))))
    A, C, Oc = P(180), P(0), (0.0, 0.0)
    B = P(80)
    D = min((abs(ang(B, C, P(-t / 100)) - cbd), P(-t / 100)) for t in range(1, 18000))[1]
    v = ang(Oc, A, D)
    return int(round(v)) if abs(v - round(v)) < 1e-6 else v
