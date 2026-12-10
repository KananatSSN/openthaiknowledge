"""ข้อ 11 — with A at the origin, O₁ = (r₁, 8 − r₁) and O₂ = (9 − r₂, r₂); tangency gives (9 − s)² + (8 − s)² = s² for s = r₁ + r₂, so
s² − 34s + 145 = 0 and s = 5.

The answer is r₁ + r₂ for a W × H rectangle. ``check`` fixes r₁ and bisects r₂."""

PARAMS = {'W': 9, 'H': 8}
ANSWER = 5
VARIANTS = [{'W': 10}, {'H': 6}, {'W': 12, 'H': 10}]
TOL = 1e-9
NOTE = 'Only the sum r₁ + r₂ is fixed; the check picks r₁ = 2.'


def solve(W=9, H=8):
    import math
    s = (2 * (W + H) - math.sqrt(4 * (W + H) ** 2 - 4 * (W * W + H * H))) / 2
    return int(round(s)) if abs(s - round(s)) < 1e-9 else s


def check(W=9, H=8):
    import math
    r1 = 2.0
    O1 = (r1, H - r1)
    lo, hi = 0.0, min(W, H) / 2
    for _ in range(200):
        r2 = (lo + hi) / 2
        O2 = (W - r2, r2)
        lo, hi = (r2, hi) if math.dist(O1, O2) > r1 + r2 else (lo, r2)
    v = r1 + lo
    return int(round(v)) if abs(v - round(v)) < 1e-6 else v
