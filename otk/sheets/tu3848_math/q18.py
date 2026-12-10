"""ข้อ 18 — when AN bisects ∠MAD, AM = BM + DN = 23 (rotate triangle ADN about A), so the side is √(23² − 14²) and the area 333.

The answer is the square's area. ``check`` finds the side by bisection on the angle condition."""

PARAMS = {'bm': 14, 'dn': 9}
ANSWER = 333
VARIANTS = [{'dn': 12}, {'bm': 10}, {'bm': 5, 'dn': 8}]
TOL = 1e-6
NOTE = "The square is placed with B at the origin, A above B and D to A's right; M is on BC and N on DC."


def solve(bm=14, dn=9):
    return (bm + dn) ** 2 - bm * bm


def check(bm=14, dn=9):
    import math
    def gap(s):
        A, M, N, D = (0.0, s), (bm, 0.0), (s, s - dn), (s, s)
        ang = lambda P: math.atan2(P[1] - A[1], P[0] - A[0])
        # A at top-left, B = (0, 0), D = (s, s): AD points along +x
        mad = abs(ang(D) - ang(M))
        nad = abs(ang(D) - ang(N))
        return mad - 2 * nad
    lo, hi = max(bm, dn) + 1e-9, 1e4
    for _ in range(300):
        mid = (lo + hi) / 2
        if (gap(lo) > 0) == (gap(mid) > 0):
            lo = mid
        else:
            hi = mid
    v = lo * lo
    return int(round(v)) if abs(v - round(v)) < 1e-6 else v
