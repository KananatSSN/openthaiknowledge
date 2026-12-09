"""ข้อ 18 — vertices A(4, −6) and B(4, 2); the parabolas meet at x = 2 and 6 (y = −2), so ABC has base 8 and height 2: area 8.

The answer is the area (the same for either crossing). ``solve`` completes the square; ``check`` finds a crossing by bisection and uses
the shoelace formula."""

PARAMS = {'p': (1, -8, 10), 'q': (-1, 8, -14)}
ANSWER = 8.0
VARIANTS = [{'p': (1, -8, 6)}, {'q': (-1, 8, -20)}, {'p': (1, -4, 0), 'q': (-1, 4, -6)}]
TOL = 1e-6


def solve(p=(1, -8, 10), q=(-1, 8, -14)):
    import math
    vx = lambda c: -c[1] / (2 * c[0])
    va = (vx(p), p[0] * vx(p) ** 2 + p[1] * vx(p) + p[2])
    vb = (vx(q), q[0] * vx(q) ** 2 + q[1] * vx(q) + q[2])
    a, b, c = p[0] - q[0], p[1] - q[1], p[2] - q[2]
    x = (-b + math.sqrt(b * b - 4 * a * c)) / (2 * a)
    return abs(vb[1] - va[1]) * abs(x - va[0]) / 2


def check(p=(1, -8, 10), q=(-1, 8, -14)):
    f = lambda c, x: c[0] * x * x + c[1] * x + c[2]
    vx = -p[1] / (2 * p[0])
    A, B = (vx, f(p, vx)), (-q[1] / (2 * q[0]), f(q, -q[1] / (2 * q[0])))
    lo, hi = vx, vx + 1e4
    for _ in range(300):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if f(p, m) < f(q, m) else (lo, m)
    C = (lo, f(p, lo))
    return abs(A[0] * (B[1] - C[1]) + B[0] * (C[1] - A[1]) + C[0] * (A[1] - B[1])) / 2
