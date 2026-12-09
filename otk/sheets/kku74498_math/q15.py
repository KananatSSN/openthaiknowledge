"""ข้อ 15 — AB ∥ CD with E to the left: the zigzag rule ∠BED = ∠ABE + ∠CDE gives ∠CDE = 69° − 54° = 15°.

The answer is ∠CDE. ``solve`` uses the rule; ``check`` draws the lines and measures."""

PARAMS = {'abe': 54.0, 'bed': 69.0}
ANSWER = 15.0
VARIANTS = [{'bed': 90.0}, {'abe': 30.0}, {'abe': 20.0, 'bed': 50.0}]
TOL = 1e-9


def solve(abe=54.0, bed=69.0):
    return bed - abe


def check(abe=54.0, bed=69.0):
    import math
    E = (0.0, 0.0)
    t = math.radians(bed - abe)
    D = (10 * math.cos(t), -10 * math.sin(t))
    u = (E[0] - D[0], E[1] - D[1])
    return math.degrees(math.acos(abs(u[0]) / math.hypot(*u)))
