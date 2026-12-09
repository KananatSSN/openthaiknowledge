"""ข้อ 7 — CD = DE with ∠CDE = 80° makes ∠DCE = 50°. FI ∥ BC between the rhombus's sides is as long as AD, so IF = AD = IH and
FIH is isosceles with apex ∠FIH = 50°: ∠IFH = 65°, which FI ∥ BC carries to ∠BGF.

The answer is ∠BGF. ``solve`` uses the angle sums; ``check`` builds the rhombus and the points in coordinates."""

PARAMS = {'cde': 80.0}
ANSWER = 65.0
VARIANTS = [{'cde': 60.0}, {'cde': 100.0}, {'cde': 90.0}]
TOL = 1e-9


def solve(cde=80.0):
    base = (180 - cde) / 2
    return (180 - base) / 2


def check(cde=80.0):
    import math
    beta = math.radians((180 - cde) / 2)
    s = 1.0
    B, C = (0.0, 0.0), (s, 0.0)
    D = (C[0] + s * math.cos(beta), C[1] + s * math.sin(beta))
    t = 0.4
    Ii = (D[0] + t * (C[0] - D[0]), D[1] + t * (C[1] - D[1]))
    Fp = (Ii[0] - s, Ii[1])                              # on AB: the translate of DC by −BC
    u = ((C[0] - D[0]) / s, (C[1] - D[1]) / s)
    H = (Ii[0] + s * u[0], Ii[1] + s * u[1])             # IH = AD = s, beyond C
    k = Fp[1] / (Fp[1] - H[1])
    G = (Fp[0] + k * (H[0] - Fp[0]), 0.0)
    v1, v2 = (B[0] - G[0], B[1] - G[1]), (Fp[0] - G[0], Fp[1] - G[1])
    return math.degrees(math.acos((v1[0] * v2[0] + v1[1] * v2[1]) / (math.hypot(*v1) * math.hypot(*v2))))
