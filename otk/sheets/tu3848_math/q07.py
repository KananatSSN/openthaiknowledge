"""ข้อ 7 — the median gives AC² = 2·1017 + 2·701 − 4·170 = 2756, and 16K² = 4·1017·701 − (1017 + 701 − 2756)² gives K = 333.

The answer is the area. Sides are given squared. ``check`` builds the triangle in coordinates and measures the median."""

PARAMS = {'ab2': 1017, 'bc2': 701, 'bd2': 170}
ANSWER = 333
VARIANTS = [{'bd2': 200}, {'ab2': 1000}, {'bc2': 650}]
TOL = 1e-6


def solve(ab2=1017, bc2=701, bd2=170):
    import math
    ac2 = 2 * ab2 + 2 * bc2 - 4 * bd2
    k16 = 4 * ab2 * bc2 - (ab2 + bc2 - ac2) ** 2
    r = math.isqrt(k16)
    return r // 4 if r * r == k16 and r % 4 == 0 else math.sqrt(k16) / 4


def check(ab2=1017, bc2=701, bd2=170):
    import math
    ab, bc = math.sqrt(ab2), math.sqrt(bc2)
    def median(t):
        A = (ab, 0.0)
        C = (bc * math.cos(t), bc * math.sin(t))
        return math.hypot((A[0] + C[0]) / 2, (A[1] + C[1]) / 2)
    lo, hi = 1e-9, math.pi - 1e-9
    target = math.sqrt(bd2)
    for _ in range(200):
        mid = (lo + hi) / 2
        if median(mid) > target:
            lo = mid
        else:
            hi = mid
    v = 0.5 * ab * bc * math.sin(lo)
    return int(round(v)) if abs(v - round(v)) < 1e-6 else v
