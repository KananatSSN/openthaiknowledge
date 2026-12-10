"""ข้อ 15 — with x = ∠BAD, the tangent-chord angle gives ∠ADE = ∠ABD = 90° − x; in triangle ACD the angle at C is 90° − 2x, so
∠DCF = 90° + 2x = 2(90° − 2x) gives x = 15° and ∠ADE = 75°.

The answer is ∠ADE for ∠DCF = k(∠ADE − ∠BAD). ``check`` builds the circle for each x and bisects the condition."""

PARAMS = {'k': 2.0}
ANSWER = 75.0
VARIANTS = [{'k': 3.0}, {'k': 1.5}, {'k': 4.0}]
TOL = 1e-6


def solve(k=2.0):
    return 90 - 90 * (k - 1) / (2 * k + 2)


def check(k=2.0):
    import math
    ang = lambda V, X, Y: math.degrees(math.acos(((X[0] - V[0]) * (Y[0] - V[0]) + (X[1] - V[1]) * (Y[1] - V[1])) / (math.dist(V, X) * math.dist(V, Y))))
    def g(x):
        # unit circle, D at the bottom (0, -1), tangent y = -1; A on the circle with ∠BAD = x, B = -A
        phi = math.radians(90 - 2 * x)       # central angle from D to B is 2x, so B sits at -90° - 2x
        B = (math.cos(math.radians(-90 - 2 * x)), math.sin(math.radians(-90 - 2 * x)))
        A = (-B[0], -B[1])
        D = (0.0, -1.0)
        t = (-1 - A[1]) / (B[1] - A[1])
        C = (A[0] + t * (B[0] - A[0]), -1.0)
        Fp = (C[0] + (C[0] - A[0]), C[1] + (C[1] - A[1]))
        E = (D[0] + (D[0] - C[0]), -1.0)
        del phi
        return ang(C, D, Fp) - k * (ang(D, A, E) - ang(A, B, D)), ang(D, A, E)
    lo, hi = 1.0, 40.0
    for _ in range(200):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if g(lo)[0] * g(m)[0] > 0 else (lo, m)
    return g(lo)[1]
