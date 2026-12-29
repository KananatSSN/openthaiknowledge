"""ข้อ 74 — ∠DBC = ∠DAC = 22°, so ∠BAC = 180 − 72 − 55 = 53°; ∠BDC stands on the same arc, total 106°.

``check`` places the points on a circle and measures."""
import math

PARAMS = {'dac': 22, 'abd': 50, 'acb': 55}
ANSWER = 106
VARIANTS = [{'dac': 30}, {'abd': 40}, {'dac': 25, 'abd': 60, 'acb': 45}]


def solve(dac=22, abd=50, acb=55):
    return 2 * (180 - (abd + dac) - acb)


def check(dac=22, abd=50, acb=55):
    turn = {'A': 0, 'B': 2 * acb, 'D': -2 * abd, 'C': -2 * abd - 2 * dac}
    P = {k: (math.cos(math.radians(t)), math.sin(math.radians(t))) for k, t in turn.items()}

    def angle(p, q, r):
        u, v = [(P[k][0] - P[q][0], P[k][1] - P[q][1]) for k in (p, r)]
        return math.degrees(math.acos((u[0] * v[0] + u[1] * v[1]) / math.hypot(*u) / math.hypot(*v)))

    assert abs(angle('A', 'B', 'D') - abd) < 1e-6
    return angle('B', 'A', 'C') + angle('B', 'D', 'C')
