"""ข้อ 24 — AC is a diameter, so ∠ABC = 90° and x = ∠BCA = 90° − 55° = 35° (option 3).

The answer is x for ∠BAC. ``check`` places B on the unit circle."""

PARAMS = {'bac': 55}
ANSWER = 35
VARIANTS = [{'bac': 40}, {'bac': 30}, {'bac': 62}]
TOL = 1e-2


def solve(bac=55):
    return 90 - bac


def check(bac=55):
    import math
    P = lambda t: (math.cos(math.radians(t)), math.sin(math.radians(t)))
    def ang(V, X, Y):
        u, w = (X[0] - V[0], X[1] - V[1]), (Y[0] - V[0], Y[1] - V[1])
        return math.degrees(math.acos((u[0] * w[0] + u[1] * w[1]) / (math.hypot(*u) * math.hypot(*w))))
    A, C = P(180), P(0)
    B = min((abs(ang(A, P(t / 100), C) - bac), P(t / 100)) for t in range(1, 18000))[1]
    v = ang(C, B, A)
    return int(round(v)) if abs(v - round(v)) < 1e-6 else v
