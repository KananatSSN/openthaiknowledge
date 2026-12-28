"""ข้อ 75 — ∠ABC = 90° gives ∠BAC = 60°, and ∠ADB = ∠ACB = 30°, total 90°.

``check`` measures on a unit circle with AC as diameter."""
import math

PARAMS = {'acb': 30, 'abd': 40}
ANSWER = 90
VARIANTS = [{'acb': 25}, {'abd': 60}, {'acb': 50, 'abd': 35}]


def solve(acb=30, abd=40):
    return (90 - acb) + acb


def check(acb=30, abd=40):
    turn = {'C': 0, 'A': 180, 'B': 180 + 2 * acb, 'D': 180 - 2 * abd}
    P = {k: (math.cos(math.radians(t)), math.sin(math.radians(t))) for k, t in turn.items()}

    def angle(p, q, r):
        u, v = [(P[k][0] - P[q][0], P[k][1] - P[q][1]) for k in (p, r)]
        return math.degrees(math.acos((u[0] * v[0] + u[1] * v[1]) / math.hypot(*u) / math.hypot(*v)))

    assert abs(angle('A', 'C', 'B') - acb) < 1e-6 and abs(angle('A', 'B', 'D') - abd) < 1e-6
    return angle('B', 'A', 'C') + angle('A', 'D', 'B')
