"""ข้อ 33 — the vectors from O to the corners add to 0, so the sum is 5(3² + 4²) = 125.

``n``, ``r`` and ``d`` are the 5, 3 and 4. ``check`` adds the squares for several places of X."""
import math

PARAMS = {'n': 5, 'r': 3, 'd': 4}
ANSWER = 125
VARIANTS = [{'n': 3}, {'r': 1, 'd': 0}, {'n': 8, 'r': 2, 'd': 7}]


def solve(n, r, d):
    return n * (r * r + d * d)


def check(n, r, d):
    P = [(r * math.cos(2 * math.pi * k / n), r * math.sin(2 * math.pi * k / n)) for k in range(n)]
    S = [sum(math.dist(p, (d * math.cos(t), d * math.sin(t))) ** 2 for p in P) for t in (0, 0.4, 1.9, 3.3)]
    return S[0] if max(S) - min(S) < 1e-9 else None
