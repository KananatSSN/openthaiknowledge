"""ข้อ 23 — AB ∥ CD with the co-interior angles split as 1 = 2 and 4 = 5: 2(∠2 + ∠4) = 180°, so the zigzag angle 3 = 180° − (∠2 + ∠4) = 90°
(option 1).

The answer is ∠3. ``check`` builds the bisectors from both crossings for a given slant and measures the angle where they meet.
"""

import math

PARAMS = {"slant": 70.0}
ANSWER = 90.0
VARIANTS = [{"slant": 50.0}, {"slant": 110.0}, {"slant": 85.0}]
TOL = 1e-6


def solve(slant=70.0):
    return 180 - 180 / 2                          # ∠2 + ∠4 is half of the co-interior 180°


def check(slant=70.0):
    t = math.radians(slant)                       # the transversal's angle with the parallels
    P, Q = (0.0, 0.0), (10 * math.cos(t), 10 * math.sin(t))
    d_bot = (math.cos(t / 2), math.sin(t / 2))    # bisects the angle above CD between CD and the transversal
    d_top = (math.cos(-(math.pi - t) / 2), math.sin(-(math.pi - t) / 2))   # bisects the angle below AB
    den = d_bot[0] * d_top[1] - d_bot[1] * d_top[0]
    s = ((Q[0] - P[0]) * d_top[1] - (Q[1] - P[1]) * d_top[0]) / den
    X = (P[0] + s * d_bot[0], P[1] + s * d_bot[1])
    u, v = (P[0] - X[0], P[1] - X[1]), (Q[0] - X[0], Q[1] - X[1])
    return math.degrees(math.acos((u[0] * v[0] + u[1] * v[1]) / (math.hypot(*u) * math.hypot(*v))))
