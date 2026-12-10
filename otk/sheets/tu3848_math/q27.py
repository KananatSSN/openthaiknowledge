"""ข้อ 27 — with D at the origin and DC along the x-axis, A = x(cos 111°, sin 111°) and B = C + x(cos 21°, sin 21°); |AB| = 46 fixes
x ≈ 13.43 and the area is 333.

The answer is the area. ``solve`` solves the quadratic for x; ``check`` finds x by bisection."""

PARAMS = {'ab': 46, 'cd': 28, 'd': 111.0, 'c': 159.0}
ANSWER = 333.0
VARIANTS = [{'ab': 40}, {'cd': 30}, {'d': 100.0, 'c': 160.0}]
TOL = 1e-6


def solve(ab=46, cd=28, d=111.0, c=159.0):
    import math
    ca, sa = math.cos(math.radians(d)), math.sin(math.radians(d))
    cb, sb = math.cos(math.radians(180 - c)), math.sin(math.radians(180 - c))
    dx, dy = cb - ca, sb - sa
    A2, B2, C2 = dx * dx + dy * dy, 2 * cd * dx, cd * cd - ab * ab
    x = (-B2 + math.sqrt(B2 * B2 - 4 * A2 * C2)) / (2 * A2)
    P = [(x * ca, x * sa), (cd + x * cb, x * sb), (float(cd), 0.0), (0.0, 0.0)]
    return abs(sum(p[0] * q[1] - q[0] * p[1] for p, q in zip(P, P[1:] + P[:1]))) / 2


def check(ab=46, cd=28, d=111.0, c=159.0):
    import math
    def pts(x):
        A = (x * math.cos(math.radians(d)), x * math.sin(math.radians(d)))
        B = (cd + x * math.cos(math.radians(180 - c)), x * math.sin(math.radians(180 - c)))
        return A, B
    lo, hi = 0.0, 10.0 * ab
    for _ in range(200):
        mid = (lo + hi) / 2
        A, B = pts(mid)
        if math.dist(A, B) < ab:
            lo = mid
        else:
            hi = mid
    A, B = pts(lo)
    # area = triangle ACD + triangle ABC
    tri = lambda P, Q, R: abs((Q[0] - P[0]) * (R[1] - P[1]) - (R[0] - P[0]) * (Q[1] - P[1])) / 2
    C, D = (float(cd), 0.0), (0.0, 0.0)
    return tri(A, C, D) + tri(A, B, C)
