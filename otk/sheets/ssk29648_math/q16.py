"""ข้อ 1.16 — ∠A = ∠C = 40°, so ∠OAD = 20°; ∠ADC = 140° is bisected by DG (70°) and DO bisects ∠ADG (35°); ∠AOD = 125° and
2(125 + 35)/5 = 64.

The answer is the value. ``check`` builds the parallelogram and the bisectors."""

PARAMS = {'c': 40.0}
ANSWER = 64.0
VARIANTS = [{'c': 60.0}, {'c': 50.0}, {'c': 30.0}]
TOL = 1e-6
NOTE = 'The construction marks are read as the bisectors the transcript describes.'


def solve(c=40.0):
    oad = c / 2
    ado = (180 - c) / 4
    aod = 180 - oad - ado
    return 2 * (aod + ado) / 5


def check(c=40.0):
    import math
    def ang(V, P, Q):
        u, w = (P[0] - V[0], P[1] - V[1]), (Q[0] - V[0], Q[1] - V[1])
        cc = (u[0] * w[0] + u[1] * w[1]) / (math.hypot(*u) * math.hypot(*w))
        return math.degrees(math.acos(max(-1.0, min(1.0, cc))))
    A = (0.0, 0.0)
    B = (10.0, 0.0)
    D = (6 * math.cos(math.radians(c)), 6 * math.sin(math.radians(c)))
    dA = (math.cos(math.radians(c / 2)), math.sin(math.radians(c / 2)))            # bisector of ∠A
    # ∠ADC = 180 − c; DG bisects it, DO bisects ∠ADG: DO makes (180 − c)/4 with DA
    da = (A[0] - D[0], A[1] - D[1])
    base = math.atan2(da[1], da[0])
    t = math.radians((180 - c) / 4)
    dD = (math.cos(base + t), math.sin(base + t))
    den = dA[0] * dD[1] - dA[1] * dD[0]
    s = ((D[0] - A[0]) * dD[1] - (D[1] - A[1]) * dD[0]) / den
    Op = (A[0] + s * dA[0], A[1] + s * dA[1])
    if Op[1] < 0:
        dD = (math.cos(base - t), math.sin(base - t))
        den = dA[0] * dD[1] - dA[1] * dD[0]
        s = ((D[0] - A[0]) * dD[1] - (D[1] - A[1]) * dD[0]) / den
        Op = (A[0] + s * dA[0], A[1] + s * dA[1])
    del B
    return 2 * (ang(Op, A, D) + ang(D, A, Op)) / 5
