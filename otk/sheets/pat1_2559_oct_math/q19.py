"""ข้อ 19 — 1/(4a) = 1/2 gives a = 1/2; tangency gives (b − 2)² = 16, b = −2. The vertex is (2, 3) and C is (4, 5):
distance √8.

f is the focal distance; the line is y = mx + k and the parabola y = ax² + bx + c. ``check`` lowers b until the parabola
just touches the line."""
import math

PARAMS = {'f': 0.5, 'm': 2, 'k': -3, 'c': 5}
ANSWER = math.sqrt(8)
TOL = 1e-6
VARIANTS = [{'f': 0.25}, {'c': 15}, {'m': 1, 'k': -4, 'c': 5}]


def solve(f, m, k, c):
    a = 1 / (4 * f)
    b = m - 2 * math.sqrt(a * (c - k))
    assert b < 0
    u, v = -b / (2 * a), math.sqrt((c - k) / a)
    return math.hypot(v - u, m * v + k - (c - b * b / (4 * a)))


def check(f, m, k, c):
    a = 1 / (4 * f)

    def lowest(g):
        lo, hi = -100.0, 100.0
        for _ in range(200):
            p, q = lo + (hi - lo) / 3, hi - (hi - lo) / 3
            lo, hi = (lo, q) if g(p) < g(q) else (p, hi)
        return (lo + hi) / 2
    lo, hi = -50.0, float(m)
    for _ in range(80):
        b = (lo + hi) / 2
        g = lambda x: a * x * x + (b - m) * x + c - k
        lo, hi = (lo, b) if g(lowest(g)) > 0 else (b, hi)
    y = lambda x: a * x * x + lo * x + c
    V, C = lowest(y), lowest(lambda x: y(x) - m * x - k)
    return math.dist((V, y(V)), (C, y(C)))
