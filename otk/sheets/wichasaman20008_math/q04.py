"""ข้อ 4 — OC is the projection of OA⃗ on OB⃗: (3 + 24 − 6)/√(9 + 36 + 4) = 21/7 = 3.

``check`` bisects t in C = tB for (A − C)·B = 0 and measures |OC|."""
import math

PARAMS = {'A': (1, -4, -3), 'B': (3, -6, 2)}
ANSWER = 3
TOL = 1e-9
VARIANTS = [{'A': (2, 2, 1)}, {'A': (0, 5, 5), 'B': (1, 2, 2)}, {'A': (4, 0, -3), 'B': (2, -1, 2)}]


def solve(A=(1, -4, -3), B=(3, -6, 2)):
    d = sum(a * b for a, b in zip(A, B))
    return abs(d) / math.sqrt(sum(b * b for b in B))


def check(A=(1, -4, -3), B=(3, -6, 2)):
    g = lambda t: sum((a - t * b) * b for a, b in zip(A, B))
    lo, hi = -100.0, 100.0
    for _ in range(200):
        mid = (lo + hi) / 2
        lo, hi = (lo, mid) if g(lo) * g(mid) <= 0 else (mid, hi)
    t = (lo + hi) / 2
    return math.sqrt(sum((t * b) ** 2 for b in B))
