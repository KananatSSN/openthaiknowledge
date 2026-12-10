"""ข้อ 1.26 — CB = CD makes ∠CBD = ∠CDB = 35°; then ∠ABD = 100° and ∠ADB = 30°; BE ∥ CD gives ∠EBD = 35°, so ∠EBA = 65° =
∠CBD + ∠ADB (statement 4).

The answer is the true statement. ``check`` builds the quadrilateral in coordinates."""

PARAMS = {'abc': 135.0, 'bcd': 110.0, 'cda': 65.0}
ANSWER = 4
VARIANTS = [{'bcd': 100.0}, {'abc': 140.0, 'cda': 60.0}, {'cda': 70.0}]


def solve(abc=135.0, bcd=110.0, cda=65.0):
    cbd = (180 - bcd) / 2
    abd = abc - cbd
    adb = cda - cbd
    bed = 180 - cda
    ebd = cbd
    eba = abd - ebd
    sts = [abs(abd + bcd - 180) < 1e-9, abs(cbd + bed - 180) < 1e-9, abs(cbd + bcd - 2 * abd) < 1e-9, abs(cbd + adb - eba) < 1e-9]
    ok = [i + 1 for i, s in enumerate(sts) if s]
    return ok[0] if len(ok) == 1 else (tuple(ok) if ok else 0)


def check(abc=135.0, bcd=110.0, cda=65.0):
    import math
    def ang(V, P, Q):
        u, w = (P[0] - V[0], P[1] - V[1]), (Q[0] - V[0], Q[1] - V[1])
        c = (u[0] * w[0] + u[1] * w[1]) / (math.hypot(*u) * math.hypot(*w))
        return math.degrees(math.acos(max(-1.0, min(1.0, c))))

    C = (0.0, 0.0)
    D = (math.cos(math.radians(-90)), math.sin(math.radians(-90)))           # CD = 1, pointing down
    B = (math.cos(math.radians(-90 + bcd)), math.sin(math.radians(-90 + bcd)))   # CB = 1 at angle bcd from CD
    # A: from D at angle cda inside, from B at angle abc
    dDC = (C[0] - D[0], C[1] - D[1])
    rot = lambda v, a: (v[0] * math.cos(math.radians(a)) - v[1] * math.sin(math.radians(a)), v[0] * math.sin(math.radians(a)) + v[1] * math.cos(math.radians(a)))
    dDA = rot(dDC, -cda)
    dBC = (C[0] - B[0], C[1] - B[1])
    dBA = rot(dBC, abc)
    den = dDA[0] * dBA[1] - dDA[1] * dBA[0]
    t = ((B[0] - D[0]) * dBA[1] - (B[1] - D[1]) * dBA[0]) / den
    A = (D[0] + t * dDA[0], D[1] + t * dDA[1])
    if abs(ang(B, C, A) - abc) > 1e-6:
        dDA = rot(dDC, cda)
        dBA = rot(dBC, -abc)
        den = dDA[0] * dBA[1] - dDA[1] * dBA[0]
        t = ((B[0] - D[0]) * dBA[1] - (B[1] - D[1]) * dBA[0]) / den
        A = (D[0] + t * dDA[0], D[1] + t * dDA[1])
    # E on DA with BE ∥ CD
    dCD = (D[0] - C[0], D[1] - C[1])
    den = dDA[0] * dCD[1] - dDA[1] * dCD[0]
    s = ((B[0] - D[0]) * dCD[1] - (B[1] - D[1]) * dCD[0]) / den
    E = (D[0] + s * dDA[0], D[1] + s * dDA[1])
    c = lambda x, y: abs(x - y) < 1e-6
    sts = [c(ang(B, A, D) + ang(C, D, B), 180), c(ang(B, C, D) + ang(E, B, D), 180), c(ang(D, B, C) + ang(C, D, B), 2 * ang(B, D, A)),
           c(ang(B, C, D) + ang(D, A, B), ang(B, E, A))]
    ok = [i + 1 for i, s in enumerate(sts) if s]
    return ok[0] if len(ok) == 1 else (tuple(ok) if ok else 0)
