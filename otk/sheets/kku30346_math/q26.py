"""ข้อ 26 — chords PS and QR meet at T, ∠RQS = 26° and ∠PRQ = 35°. ∠RPS = ∠RQS and ∠PSQ = ∠PRQ (same arcs), so PRT ~ QST (true);
QTS has angles 26°, 35°, 119° (not isosceles); ∠RPS = 26°, not 35°; ∠RTS = 26° + 35° = 61°, not 52°. Option 1.

The answer is the true option (a tuple if several). ``solve`` uses inscribed angles; ``check`` places the points on a circle and
measures.
"""

import math

PARAMS = {"rqs": 26.0, "prq": 35.0}
ANSWER = 1
VARIANTS = [{"rqs": 30.0, "prq": 40.0}, {"rqs": 20.0, "prq": 50.0}, {"rqs": 25.0, "prq": 27.0}]


def _pick(c):
    hits = [k for k, v in c.items() if v]
    return hits[0] if len(hits) == 1 else (tuple(hits) if hits else None)


def solve(rqs=26.0, prq=35.0):
    t = 180 - rqs - prq                           # ∠QTS
    q_ang, s_ang = rqs, prq
    iso = math.isclose(q_ang, s_ang) or math.isclose(q_ang, t) or math.isclose(s_ang, t)
    return _pick({1: True, 2: iso, 3: math.isclose(rqs, 35), 4: math.isclose(rqs + prq, 52)})


def check(rqs=26.0, prq=35.0):
    pt = lambda d: (math.cos(math.radians(d)), math.sin(math.radians(d)))
    gap = (360 - 2 * rqs - 2 * prq) / 2
    P, Q = pt(0), pt(2 * prq)
    S = pt(2 * prq + gap)
    R = pt(2 * prq + gap + 2 * rqs)
    d1, d2 = (S[0] - P[0], S[1] - P[1]), (R[0] - Q[0], R[1] - Q[1])
    den = d1[0] * d2[1] - d1[1] * d2[0]
    s = ((Q[0] - P[0]) * d2[1] - (Q[1] - P[1]) * d2[0]) / den
    T = (P[0] + s * d1[0], P[1] + s * d1[1])

    def ang(A, B, C):
        u, v = (A[0] - B[0], A[1] - B[1]), (C[0] - B[0], C[1] - B[1])
        return math.degrees(math.acos((u[0] * v[0] + u[1] * v[1]) / (math.hypot(*u) * math.hypot(*v))))

    prt = sorted((ang(R, P, T), ang(P, R, T), ang(P, T, R)))
    qst = sorted((ang(S, Q, T), ang(Q, S, T), ang(Q, T, S)))
    sides = sorted((math.dist(Q, T), math.dist(T, S), math.dist(Q, S)))
    return _pick({1: all(math.isclose(a, b, abs_tol=1e-6) for a, b in zip(prt, qst)),
                  2: math.isclose(sides[0], sides[1]) or math.isclose(sides[1], sides[2]),
                  3: math.isclose(ang(R, P, S), 35, abs_tol=1e-6), 4: math.isclose(ang(R, T, S), 52, abs_tol=1e-6)})
