"""ข้อ 26 — the least taxi distance from A(−6, 8) to 8x − 5y − 40 = 0 is |8(−6) − 5(8) − 40| / max(8, 5) = 128/8 = 16 (move along the
axis in which the line changes fastest).

The answer is the distance. ``check`` runs a ternary search along the line (the distance is convex in x).
"""

PARAMS = {"line": (8, -5, -40), "A": (-6, 8)}
ANSWER = 16.0
VARIANTS = [{"A": (0, 0)}, {"line": (3, 4, -12)}, {"line": (1, -1, 0), "A": (5, -5)}]
TOL = 1e-6


def solve(line=(8, -5, -40), A=(-6, 8)):
    a, b, c = line
    return abs(a * A[0] + b * A[1] + c) / max(abs(a), abs(b))


def check(line=(8, -5, -40), A=(-6, 8)):
    a, b, c = line

    def f(x):
        y = -(a * x + c) / b
        return abs(x - A[0]) + abs(y - A[1])
    lo, hi = -1e4, 1e4
    for _ in range(300):
        m1, m2 = lo + (hi - lo) / 3, hi - (hi - lo) / 3
        lo, hi = (lo, m2) if f(m1) < f(m2) else (m1, hi)
    return f((lo + hi) / 2)
