"""ข้อ 38 — ∠C = 3∠A in an isosceles ABC gives A = 180°/7, B = C = 540°/7; ∠DBE = 360°/7 so ∠EBC = 180°/7 and ∠AEB = 720°/7. ADE
isosceles: AD = AE gives ∠BED = 180°/7 = ∠EBC (ruled out); DA = DE gives ∠BED = 720°/7 − 180°/7 = 540°/7; EA = ED puts D at B.

The answer is ∠BED. ``k1``, ``k2`` from ∠ACB = k1·∠A and ∠DBE = k2·∠A. ``solve`` uses angle sums; ``check`` builds the figure and
places D by bisection for each kind of isosceles triangle."""

from fractions import Fraction

PARAMS = {'k1': 3, 'k2': 2}
ANSWER = 540 / 7
VARIANTS = [{'k1': 2, 'k2': 1}, {'k1': 3, 'k2': 1}, {'k1': 4, 'k2': 2}]
TOL = 1e-6


def solve(k1=3, k2=2):
    A = Fraction(180, 1 + 2 * k1)
    B = k1 * A
    ebc = B - k2 * A
    aeb = 180 - A - k2 * A
    out = []
    for aed in ((180 - A) / 2, A, 180 - 2 * A):      # AD = AE, DA = DE, EA = ED
        bed = aeb - aed
        if 0 < bed and bed != ebc:
            out.append(float(bed))
    return out[0] if len(out) == 1 else tuple(out)


def check(k1=3, k2=2):
    import math
    A_ = math.radians(180 / (1 + 2 * k1))
    Bang = k1 * A_
    B, C = (0.0, 0.0), (1.0, 0.0)
    A = (0.5, 0.5 * math.tan(Bang))
    # E on AC with ∠ABE = k2·A
    a = Bang - k2 * A_                                 # ∠EBC
    t = ((A[0]) * math.sin(a) - A[1] * math.cos(a)) / ((A[0] - C[0]) * math.sin(a) - (A[1] - C[1]) * math.cos(a))
    E = (A[0] + t * (C[0] - A[0]), A[1] + t * (C[1] - A[1]))

    def ang(V, P, Q):
        u, w = (P[0] - V[0], P[1] - V[1]), (Q[0] - V[0], Q[1] - V[1])
        return math.degrees(math.acos(max(-1.0, min(1.0, (u[0] * w[0] + u[1] * w[1]) / (math.hypot(*u) * math.hypot(*w))))))

    out = []
    tests = [lambda D: math.dist(A, D) - math.dist(A, E), lambda D: math.dist(D, A) - math.dist(D, E),
             lambda D: math.dist(E, D) - math.dist(E, A)]
    for f in tests:
        P = lambda s: (A[0] + s * (B[0] - A[0]), A[1] + s * (B[1] - A[1]))
        grid = [i / 2000 for i in range(1, 2000)]
        for lo, hi in zip(grid, grid[1:]):
            if (f(P(lo)) > 0) != (f(P(hi)) > 0):
                for _ in range(100):
                    m = (lo + hi) / 2
                    lo, hi = (m, hi) if (f(P(m)) > 0) == (f(P(lo)) > 0) else (lo, m)
                D = P(lo)
                bed, ebc = ang(E, B, D), ang(B, E, C)
                if abs(bed - ebc) > 1e-6:
                    out.append(round(bed, 9))
    out = sorted(set(out))
    return out[0] if len(out) == 1 else tuple(out)
