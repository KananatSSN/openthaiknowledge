"""ข้อ 16 — the figure: triangle DBC is right-angled at B with ∠BDC = 30° and BC = 2, so BD = 2/tan 30° = 2√3; triangle ADB is
right-angled at D, so AB = √(288 + 12) = 10√3 and sin BAD = BD/AB = 1/5.

The answer is sin BAD. ``check`` places D = (0, 0), B on the x-axis, A on the y-axis and measures the angle."""

import math

PARAMS = {'bc': 2, 'angle': 30, 'ad': 12 * math.sqrt(2)}
ANSWER = 0.2
VARIANTS = [{'angle': 45}, {'bc': 3, 'ad': 4}, {'angle': 60, 'ad': 1}]


def solve(bc=2, angle=30, ad=12 * math.sqrt(2)):
    bd = bc / math.tan(math.radians(angle))
    return bd / math.hypot(ad, bd)


def check(bc=2, angle=30, ad=12 * math.sqrt(2)):
    # C = B + bc·(unit ⊥ DB); bisect on DB until ∠BDC = angle
    lo, hi = 1e-9, 1e6
    for _ in range(300):
        b = (lo + hi) / 2
        lo, hi = (b, hi) if math.degrees(math.atan2(bc, b)) > angle else (lo, b)
    D, B, A = (0.0, 0.0), (lo, 0.0), (0.0, ad)
    u, v = (D[0] - A[0], D[1] - A[1]), (B[0] - A[0], B[1] - A[1])
    cross = u[0] * v[1] - u[1] * v[0]
    return abs(cross) / (math.hypot(*u) * math.hypot(*v))
