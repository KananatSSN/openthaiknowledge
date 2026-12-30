"""ข้อ 26 — A lies 1.5 times as high as G: (3, 4.5); the perimeter is 6 + 3√13.

``check`` finds A by bisection; g is the 3."""
from math import dist, sqrt

PARAMS = {'g': 3}
ANSWER = 22
VARIANTS = [{'g': 2}]


def solve(g=3):
    # AB = AC = 1.5 root (4 + g g) for every g
    n = 4 + g * g
    k = 3
    while n % 4 == 0:
        n, k = n // 4, 2 * k
    return 6 + k + n


def check(g=3):
    def area(*p):
        return abs(sum(a[0] * b[1] - a[1] * b[0] for a, b in zip(p, p[1:] + p[:1]))) / 2
    G, D, F, C = (2, g), (1, 0), (4, 0), (6, 0)
    lo, hi = 1.0, 9.0
    for _ in range(100):
        k = (lo + hi) / 2
        A = (2 * k, g * k)
        lo, hi = (k, hi) if area(A, G, D, F) < area(G, D, C) else (lo, k)
    per = dist(A, (0, 0)) + dist(A, C) + 6
    return next(6 + b + c for c in range(2, 60) for b in range(2, 20) if all(c % (d * d) for d in range(2, 8)) and abs(6 + b * sqrt(c) - per) < 1e-9)

