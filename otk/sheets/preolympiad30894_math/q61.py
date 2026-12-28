"""ข้อ 61 — ∠ABC = 90° (AC is a diameter), so ∠DBC = 30° = x; ∠ACB = 75°, so y = 15 and x − y = 15°.

``check`` places the points."""
import math

PARAMS = {'abd': 60, 'cad': 75}
ANSWER = 15
VARIANTS = [{'abd': 65}, {'cad': 70}, {'abd': 50, 'cad': 65}]


def solve(abd=60, cad=75):
    return (90 - abd) - (90 - cad)


def check(abd=60, cad=75):
    # A = (0, 1), C = (0, −1), O the origin; AD leaves A at angle cad from AC
    c = math.radians(cad)
    A, C = (0.0, 1.0), (0.0, -1.0)
    d = (math.sin(c), -math.cos(c))
    k = 2 * d[1]                                 # CB runs along −d and meets the circle again
    B = (C[0] + k * d[0], C[1] + k * d[1])
    b = math.radians(abd)
    u = (A[0] - B[0], A[1] - B[1])               # turn BA clockwise by ∠ABD to get BD
    v = (u[0] * math.cos(b) + u[1] * math.sin(b), -u[0] * math.sin(b) + u[1] * math.cos(b))
    s = ((B[0] - A[0]) * v[1] - (B[1] - A[1]) * v[0]) / (d[0] * v[1] - d[1] * v[0])
    D = (A[0] + s * d[0], A[1] + s * d[1])

    def angle(p, q, r):
        m, n = (p[0] - q[0], p[1] - q[1]), (r[0] - q[0], r[1] - q[1])
        return math.degrees(math.acos((m[0] * n[0] + m[1] * n[1]) / math.hypot(*m) / math.hypot(*n)))

    return angle(A, D, B) - angle(B, A, C)
