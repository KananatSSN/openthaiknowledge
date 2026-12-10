"""ข้อ 14 — CB = CD makes ∠BCD = 180° − 2B and BC = BE makes ∠CBE = 180° − 2C; in BFC these add to 80°, so B + C = 140° and
∠A = 40°.

The answer is ∠BAC. ``check`` builds the triangle (B = C), places D and E, and bisects on A until ∠BFC matches."""

PARAMS = {'bfc': 100.0}
ANSWER = 40.0
VARIANTS = [{'bfc': 110.0}, {'bfc': 120.0}, {'bfc': 95.0}]
TOL = 1e-6


def solve(bfc=100.0):
    return 180 - (360 - (180 - bfc)) / 2


def check(bfc=100.0):
    import math

    def bfc_of(a):
        b = math.radians((180 - a) / 2)
        B, C = (0.0, 0.0), (1.0, 0.0)
        A = (0.5, 0.5 * math.tan(b))
        uAB = ((A[0] - B[0]) / math.dist(A, B), (A[1] - B[1]) / math.dist(A, B))
        # D on BA with CD = 1: |B + t uAB − C| = 1
        bb = 2 * (uAB[0] * (B[0] - C[0]) + uAB[1] * (B[1] - C[1]))
        cc = (B[0] - C[0]) ** 2 + (B[1] - C[1]) ** 2 - 1
        t = (-bb + math.sqrt(bb * bb - 4 * cc)) / 2
        D = (B[0] + t * uAB[0], B[1] + t * uAB[1])
        E = (1 - D[0], D[1])                         # mirror image: BE = 1
        d1, d2 = (E[0] - B[0], E[1] - B[1]), (D[0] - C[0], D[1] - C[1])
        den = d1[0] * d2[1] - d1[1] * d2[0]
        s = ((C[0] - B[0]) * d2[1] - (C[1] - B[1]) * d2[0]) / den
        Fp = (B[0] + s * d1[0], B[1] + s * d1[1])
        u, v = (B[0] - Fp[0], B[1] - Fp[1]), (C[0] - Fp[0], C[1] - Fp[1])
        return math.degrees(math.acos((u[0] * v[0] + u[1] * v[1]) / (math.hypot(*u) * math.hypot(*v))))

    lo, hi = 1.0, 59.0
    for _ in range(200):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if (bfc_of(m) - bfc) * (bfc_of(lo) - bfc) > 0 else (lo, m)
    return lo
