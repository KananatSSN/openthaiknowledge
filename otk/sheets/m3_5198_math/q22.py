"""ข้อ 22 — ∠BAC = 40° gives arc BC = 80°; ∠CBD = 30° gives arc CD = 60°; in isosceles OBD, ∠BOD = 140°, so x = ∠ODB = 20° (option 1).

The answer is x for ∠BAC and ∠CBD. ``check`` places the points on the unit circle (A at 180°, C at 0°)."""

PARAMS = {'bac': 40, 'cbd': 30}
ANSWER = 20
VARIANTS = [{'bac': 30}, {'cbd': 20}, {'bac': 35, 'cbd': 25}]
TOL = 1e-2
NOTE = 'Read from the figure: AC is a horizontal diameter, B above and D below on the right, x = ∠ODB.'


def solve(bac=40, cbd=30):
    return (180 - (2 * bac + 2 * cbd)) // 2 if (2 * bac + 2 * cbd) % 2 == 0 else (180 - 2 * bac - 2 * cbd) / 2


def check(bac=40, cbd=30):
    import math
    P = lambda t: (math.cos(math.radians(t)), math.sin(math.radians(t)))
    def ang(V, X, Y):
        u, w = (X[0] - V[0], X[1] - V[1]), (Y[0] - V[0], Y[1] - V[1])
        return math.degrees(math.acos((u[0] * w[0] + u[1] * w[1]) / (math.hypot(*u) * math.hypot(*w))))
    A, C, Oc = P(180), P(0), (0.0, 0.0)
    B = min((abs(ang(A, P(t / 100), C) - bac), P(t / 100)) for t in range(1, 18000))[1]
    D = min((abs(ang(B, C, P(-t / 100)) - cbd), P(-t / 100)) for t in range(1, 18000))[1]
    v = ang(D, Oc, B)
    return int(round(v)) if abs(v - round(v)) < 1e-6 else v
