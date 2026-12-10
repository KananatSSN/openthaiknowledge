"""ข้อ 25 — by the tangent–chord angle, ∠BCA = ∠FBA = 65° and ∠ABC = ∠DCA = 40°, so x = ∠BAC = 180° − 65° − 40° = 75° (option 3).

The answer is x for ∠FBA and ∠DCA. ``check`` places B at the top, finds A and C from the tangent angles, and measures."""

PARAMS = {'fba': 65, 'dca': 40}
ANSWER = 75
VARIANTS = [{'fba': 50}, {'dca': 55}, {'fba': 70, 'dca': 30}]
TOL = 1e-2
NOTE = 'Read from the figure: B at the top with tangent FBG, C at the bottom with tangent DCE, A on the lower left.'


def solve(fba=65, dca=40):
    return 180 - fba - dca


def check(fba=65, dca=40):
    import math
    P = lambda t: (math.cos(math.radians(t)), math.sin(math.radians(t)))
    def ang(V, X, Y):
        u, w = (X[0] - V[0], X[1] - V[1]), (Y[0] - V[0], Y[1] - V[1])
        return math.degrees(math.acos((u[0] * w[0] + u[1] * w[1]) / (math.hypot(*u) * math.hypot(*w))))
    B = P(90)
    F = (B[0] - 1, B[1])                     # tangent at B, toward the left
    A = min((abs(ang(B, F, P(t / 100)) - fba), t / 100) for t in range(9001, 27000))[1]
    # C on the circle, tangent at C with D to the left
    best = None
    for i in range(int(A * 100) + 1, 45000):
        t = i / 100
        C = P(t)
        D = (C[0] + math.sin(math.radians(t)), C[1] - math.cos(math.radians(t)))   # tangent direction at C
        if D[0] > C[0]:
            D = (2 * C[0] - D[0], 2 * C[1] - D[1])
        e = abs(ang(C, D, P(A)) - dca)
        if best is None or e < best[0]:
            best = (e, C)
    v = ang(P(A), B, best[1])
    return int(round(v)) if abs(v - round(v)) < 1e-6 else v
