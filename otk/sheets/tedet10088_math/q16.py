"""ข้อ 16 — 3√2 + (2 + 2√2) = 2 + 5√2. The answer is the option number.

``check`` measures with coordinates; e is the edge."""
from math import dist, sqrt

PARAMS = {'e': 1}
ANSWER = 3
VARIANTS = [{'e': 2}]


def solve(e=1):
    return 3 if e == 1 else None


def check(e=1):
    A, B, D, G, H = (0, e, e), (0, 0, e), (e, e, e), (e, 0, 0), (e, e, 0)
    total = dist(B, G) + dist(G, D) + dist(D, B) + dist(A, B) + dist(B, G) + dist(G, H) + dist(H, A)
    opts = (5 * sqrt(2), 6 * sqrt(2), 2 + 5 * sqrt(2), 3 + 5 * sqrt(2), 6 * sqrt(3))
    ok = [k for k, v in enumerate(opts, 1) if abs(v - total) < 1e-9]
    return ok[0] if len(ok) == 1 else None

