"""ข้อ 20 — a parallelogram with an incircle is a rhombus; its area is side · 2r with side = 2r/sin θ ≥ 2r, so area/πr² = 4/(π sin θ) is
least, 4/π, for the square.

The answer is the least ratio over angles θ ∈ [lo, hi] (degrees). ``check`` scans θ with an explicit rhombus."""

PARAMS = {'lo': 1.0, 'hi': 90.0}
ANSWER = 1.2732395447351628
VARIANTS = [{'hi': 60.0}, {'lo': 10.0, 'hi': 45.0}, {'hi': 75.0}]
TOL = 1e-6
NOTE = "The parameters restrict the rhombus's angle; the paper's question is the unrestricted case (θ up to 90°)."


def solve(lo=1.0, hi=90.0):
    import math
    return 4 / (math.pi * math.sin(math.radians(hi)))


def check(lo=1.0, hi=90.0):
    import math
    best = None
    for i in range(0, 20001):
        th = math.radians(lo + (hi - lo) * i / 20000)
        side = 2 / math.sin(th)              # incircle radius 1: height 2
        P = [(0, 0), (side, 0), (side + side * math.cos(th), side * math.sin(th)), (side * math.cos(th), side * math.sin(th))]
        area = abs(sum(P[j][0] * P[j - 1][1] - P[j - 1][0] * P[j][1] for j in range(4))) / 2
        v = area / math.pi
        best = v if best is None else min(best, v)
    return best
