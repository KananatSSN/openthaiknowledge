"""ข้อ 15 — F is the incentre, so ∠AFC = 90° + B/2 and ∠DFC = 90° − B/2; setting that equal to B gives B = 60°.

The answer is x. ``solve`` solves 90 − x/2 = x; ``check`` builds triangles with angle B, finds F and bisects on B."""

PARAMS = {'k': 1}
ANSWER = 60.0
VARIANTS = [{'k': 2}, {'k': 0.5}, {'k': 3}]
TOL = 1e-6
NOTE = 'k = 1 is the paper (∠DFC = ∠B); variants set ∠DFC = k∠B.'


def solve(k=1):
    return 90 / (k + 0.5)


def check(k=1):
    import math

    def dfc(B):
        A_ang = (180 - B) / 2
        Bp, C = (0.0, 0.0), (1.0, 0.0)
        # A from angle B at B and angle C = A_ang at C
        tB, tC = math.tan(math.radians(B)), math.tan(math.radians(A_ang))
        x = tC / (tB + tC)
        A = (x, x * tB)
        a, b, c = math.dist(Bp, C), math.dist(A, C), math.dist(A, Bp)
        inc = ((a * A[0] + b * Bp[0] + c * C[0]) / (a + b + c), (a * A[1] + b * Bp[1] + c * C[1]) / (a + b + c))
        u, v = (A[0] - inc[0], A[1] - inc[1]), (C[0] - inc[0], C[1] - inc[1])
        afc = math.degrees(math.acos((u[0] * v[0] + u[1] * v[1]) / (math.hypot(*u) * math.hypot(*v))))
        return 180 - afc

    lo, hi = 1.0, 170.0
    for _ in range(200):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if dfc(m) > k * m else (lo, m)
    return lo
