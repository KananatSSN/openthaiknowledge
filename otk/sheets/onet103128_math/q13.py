"""ข้อ 13 — B = 90°, so D is as far from B as from A and C; angle ABD = 20° and ADB = 180° − 40° = 140°.

``check`` uses coordinates."""
import math

PARAMS = {'angle': 20}
ANSWER = 140
VARIANTS = [{'angle': 35}, {'angle': 50}]


def solve(angle=20):
    return 180 - 2 * angle


def check(angle=20):
    a = math.radians(angle)
    A, B, C = (math.cos(a), 0), (0, 0), (0, math.sin(a))
    D = ((A[0] + C[0]) / 2, (A[1] + C[1]) / 2)
    u, v = (A[0] - D[0], A[1] - D[1]), (B[0] - D[0], B[1] - D[1])
    return math.degrees(math.acos((u[0] * v[0] + u[1] * v[1]) / (math.hypot(*u) * math.hypot(*v))))
