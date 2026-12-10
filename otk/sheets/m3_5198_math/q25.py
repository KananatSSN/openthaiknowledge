"""ข้อ 25 — DB is a diameter, so ∠DAB = 90°; ∠DAC = 90° − 28° = 62°, and x = ∠DBC = ∠DAC = 62° (option 4).

The answer is x for ∠CAB. ``check`` places D at the top, B at the bottom, A on the left and C on the right."""

PARAMS = {'cab': 28}
ANSWER = 62
VARIANTS = [{'cab': 20}, {'cab': 40}, {'cab': 35}]
TOL = 1e-2
NOTE = "The figure's other marked angles (∠ADB = 44°, ∠DCA = 46°) are consistent with this but not needed."


def solve(cab=28):
    return 90 - cab


def check(cab=28):
    import math
    P = lambda t: (math.cos(math.radians(t)), math.sin(math.radians(t)))
    def ang(V, X, Y):
        u, w = (X[0] - V[0], X[1] - V[1]), (Y[0] - V[0], Y[1] - V[1])
        return math.degrees(math.acos((u[0] * w[0] + u[1] * w[1]) / (math.hypot(*u) * math.hypot(*w))))
    D, B = P(90), P(270)
    A = P(200)
    C = min((abs(ang(A, P(t / 100), B) - cab), P(t / 100)) for t in range(-8999, 8999))[1]
    v = ang(B, D, C)
    return int(round(v)) if abs(v - round(v)) < 1e-6 else v
