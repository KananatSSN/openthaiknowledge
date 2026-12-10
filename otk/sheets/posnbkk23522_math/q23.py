"""ข้อ 23 — AB = 39 and the tangent from B makes sin∠ABD = 15/39 = 5/13, so CE = BC·tan∠ABD = 24·5/12 = 10 and [ABE] = ½·39·10 = 195.

The answer is the area for radii r (small) and R (large). ``check`` constructs the tangent from B numerically."""

PARAMS = {'r': 15, 'R': 24}
ANSWER = 195
VARIANTS = [{'r': 5, 'R': 8}, {'r': 7, 'R': 18}, {'r': 9, 'R': 9}]
TOL = 1e-9


def solve(r=15, R=24):
    import math
    d = r + R
    t = r / math.sqrt(d * d - r * r)
    v = d * R * t / 2
    return int(round(v)) if abs(v - round(v)) < 1e-6 else v


def check(r=15, R=24):
    import math
    A, B = (0.0, 0.0), (float(r + R), 0.0)
    C = (float(r), 0.0)
    # tangent point D on the small circle with AD ⊥ BD, upper half
    lo, hi = 0.0, math.pi
    f = lambda th: (r * math.cos(th) - B[0]) * math.cos(th) + r * math.sin(th) * math.sin(th)
    for _ in range(200):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if f(lo) * f(m) > 0 else (lo, m)
    D = (r * math.cos(lo), r * math.sin(lo))
    t = (C[0] - B[0]) / (D[0] - B[0])
    E = (C[0], B[1] + t * (D[1] - B[1]))
    v = abs((B[0] - A[0]) * (E[1] - A[1]) - (E[0] - A[0]) * (B[1] - A[1])) / 2
    return int(round(v)) if abs(v - round(v)) < 1e-6 else v
