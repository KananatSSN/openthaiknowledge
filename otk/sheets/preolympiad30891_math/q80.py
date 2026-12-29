"""ข้อ 80 — ∠AEB = 180° − 96° = 84°, so ∠ABE = 46°; ∠CDE stands on the same arc AC, so the sum is 92°.

``check`` places A, B, C, D on a circle and measures the two angles."""
import math

PARAMS = {'bae': 50, 'bed': 96}
ANSWER = 92
VARIANTS = [{'bae': 40}, {'bed': 110}, {'bae': 35, 'bed': 88}]


def solve(bae=50, bed=96):
    return 2 * (180 - bae - (180 - bed))


def check(bae=50, bed=96):
    # arc BD = 2∠BAD and arc AC = 2∠ABC, with ∠BED = half the sum of arcs BD and AC
    bd, ac = 2 * bae, 2 * (bed - bae)
    ab = (360 - bd - ac) / 2.5                   # any split of the rest
    at = {'A': 0.0, 'B': ab, 'D': ab + bd, 'C': 360.0 - ac}
    P = {k: (math.cos(math.radians(t)), math.sin(math.radians(t))) for k, t in at.items()}

    def angle(p, q, r):
        a = math.atan2(P[p][1] - P[q][1], P[p][0] - P[q][0]) - math.atan2(P[r][1] - P[q][1], P[r][0] - P[q][0])
        a = abs(math.degrees(a)) % 360
        return min(a, 360 - a)

    assert abs(angle('B', 'A', 'D') - bae) < 1e-6
    return angle('A', 'B', 'C') + angle('C', 'D', 'A')
