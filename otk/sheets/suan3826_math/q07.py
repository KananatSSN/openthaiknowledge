"""ข้อ 7 — BC = BE gives ∠BCE = ∠BEC = 67°; ∠ECD = 14°, so ∠DEC = 57° = ∠AEF (A, E, D in line); ∠BEF = 113°, so ∠BEA = 56° =
∠BAE (AB = BE), ∠ABE = 68°, ∠FBE = 41° and ∠BFE = 180 − 113 − 41 = 26°.

The answer is ∠BFE. A, E and D are read as collinear, as the figure draws them. ``check`` builds the figure in coordinates."""

PARAMS = {'abg': 27.0, 'cbe': 46.0, 'bcd': 81.0, 'cde': 109.0}
ANSWER = 26.0
VARIANTS = [{'abg': 20.0}, {'cbe': 50.0}, {'bcd': 85.0}]
TOL = 1e-6
NOTE = 'A, E and D are read as collinear from the figure, as the transcript does.'


def solve(abg=27.0, cbe=46.0, bcd=81.0, cde=109.0):
    bce = (180 - cbe) / 2
    ecd = bcd - bce
    dec = 180 - cde - ecd
    bef = 180 - bce
    bea = bef - dec
    abe = 180 - 2 * bea
    fbe = abe - abg
    return 180 - bef - fbe


def check(abg=27.0, cbe=46.0, bcd=81.0, cde=109.0):
    import math
    rot = lambda v, a: (v[0] * math.cos(a) - v[1] * math.sin(a), v[0] * math.sin(a) + v[1] * math.cos(a))
    def ang(V, X, Y):
        u, w = (X[0] - V[0], X[1] - V[1]), (Y[0] - V[0], Y[1] - V[1])
        return math.degrees(math.acos(max(-1, min(1, (u[0] * w[0] + u[1] * w[1]) / (math.hypot(*u) * math.hypot(*w))))))
    def side(P, Q, X):
        return (Q[0] - P[0]) * (X[1] - P[1]) - (Q[1] - P[1]) * (X[0] - P[0])
    B, E = (0.0, 0.0), (1.0, 0.0)
    C = rot(E, -math.radians(cbe))
    # D: ray from C at bcd to CB, on the far side of CE from B
    cb = (B[0] - C[0], B[1] - C[1])
    for sgn in (1, -1):
        d = rot(cb, sgn * math.radians(bcd))
        probe = (C[0] + d[0], C[1] + d[1])
        if side(C, E, probe) * side(C, E, B) < 0:
            break
    lo, hi = 1e-6, 50.0
    f = lambda t: ang((C[0] + t * d[0], C[1] + t * d[1]), C, E) - cde
    for _ in range(200):
        mid = (lo + hi) / 2
        if (f(lo) > 0) == (f(mid) > 0):
            lo = mid
        else:
            hi = mid
    D = (C[0] + lo * d[0], C[1] + lo * d[1])
    # A on ray from E away from D with |AB| = |BE| = 1
    u = (E[0] - D[0], E[1] - D[1])
    n = math.hypot(*u)
    u = (u[0] / n, u[1] / n)
    s = -2 * (E[0] * u[0] + E[1] * u[1])
    A = (E[0] + s * u[0], E[1] + s * u[1])
    # F on ray from E away from C, hit by the ray from B turned from BA towards BE by abg
    ba = A
    turn = math.radians(abg) * (1 if side(B, A, E) > 0 else -1)
    r = rot(ba, turn)
    v = (E[0] - C[0], E[1] - C[1])
    den = r[0] * v[1] - r[1] * v[0]
    t = (E[0] * v[1] - E[1] * v[0]) / den
    Fp = (t * r[0], t * r[1])
    return ang(Fp, B, E)
