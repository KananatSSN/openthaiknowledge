"""ข้อ 18 — the centre is (1, 2) and the radius 3√10; from the centre through A in the direction (3, 1): B = (10, 5), and 3a + 2b = 40.

``A`` is the point. ``check`` narrows the angle of B."""
import math

PARAMS = {'A': (4, 3)}
ANSWER = 40
TOL = 1e-5
VARIANTS = [{'A': (2, 5)}, {'A': (-2, 1)}, {'A': (31, 22)}]


def solve(A):
    x, y = A[0] - 1, A[1] - 2
    k = math.sqrt(90 / (x * x + y * y))
    return 3 * (1 + k * x) + 2 * (2 + k * y)


def check(A):
    B = lambda t: (1 + math.sqrt(90) * math.cos(t), 2 + math.sqrt(90) * math.sin(t))
    gap = lambda t: math.dist(B(t), A)
    best = min((k * math.pi / 180 for k in range(360)), key=gap)
    lo, hi = best - 0.02, best + 0.02
    for _ in range(100):
        p, q = lo + (hi - lo) / 3, hi - (hi - lo) / 3
        lo, hi = (p, hi) if gap(p) > gap(q) else (lo, q)
    return 3 * B(lo)[0] + 2 * B(lo)[1]
