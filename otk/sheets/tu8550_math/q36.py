"""ข้อ 36 — AB = 20 with tan B = 3/4 gives AC = 12, BC = 16; AD = 13 puts DC = 5, so cos∠ADC = 5/13.

The answer is cos∠ADC. ``check`` places D on BC by bisection."""

PARAMS = {'ab': 20, 'tan': (3, 4), 'ad': 13}
ANSWER = 5 / 13
VARIANTS = [{'ad': 15}, {'ab': 25, 'ad': 17}, {'tan': (4, 3), 'ad': 17}]
TOL = 1e-9


def solve(ab=20, tan=(3, 4), ad=13):
    import math
    p, q = tan
    h = math.hypot(p, q)
    ac = ab * p / h
    dc = math.sqrt(ad * ad - ac * ac)
    return dc / ad


def check(ab=20, tan=(3, 4), ad=13):
    import math
    p, q = tan
    t = math.atan2(p, q)
    C = (0.0, 0.0)
    B = (ab * math.cos(t), 0.0)
    A = (0.0, ab * math.sin(t))
    lo, hi = 0.0, B[0]
    for _ in range(200):
        m = (lo + hi) / 2
        if math.dist(A, (m, 0.0)) < ad:
            lo = m
        else:
            hi = m
    D = (lo, 0.0)
    u, w = (A[0] - D[0], A[1] - D[1]), (C[0] - D[0], C[1] - D[1])
    return (u[0] * w[0] + u[1] * w[1]) / (math.hypot(*u) * math.hypot(*w))
