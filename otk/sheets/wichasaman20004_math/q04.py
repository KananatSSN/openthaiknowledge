"""ข้อ 4 — AD = AB/2 makes ∠B = 30° and ∠BAD = 60°; AD = DC makes ∠DAC = 45°: ∠A = 105°.

The answer is ∠A in degrees for AD = AB/p and AD/DC = q. ``check`` places D at the origin and measures
the angle at A with vectors."""

import math

PARAMS = {'p': 2, 'q': 1}
ANSWER = 105
VARIANTS = [{'q': math.sqrt(3)}, {'p': math.sqrt(2)}, {'p': 2 / math.sqrt(3), 'q': 1 / math.sqrt(3)}]


def solve(p=2, q=1):
    bad = 90 - math.degrees(math.asin(1 / p))         # ∠BAD = 90° − ∠B, sin B = AD/AB
    dac = math.degrees(math.atan(1 / q))              # tan DAC = DC/AD
    return bad + dac


def check(p=2, q=1):
    A, B, C = (0.0, 1.0), (-math.sqrt(p * p - 1), 0.0), (1 / q, 0.0)
    u, v = (B[0] - A[0], B[1] - A[1]), (C[0] - A[0], C[1] - A[1])
    return math.degrees(math.acos((u[0] * v[0] + u[1] * v[1]) / (math.hypot(*u) * math.hypot(*v))))
