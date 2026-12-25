"""ข้อ 27 — with t = √(x² − x + 3): t² − t − 6 = 0, t = 3, x² − x − 6 = 0, x = 3 or −2, and 9 + 4 = 13.

15 is ``r``. ``check`` scans the printed equation."""
import math

PARAMS = {'r': 15}
ANSWER = 13
TOL = 1e-6
VARIANTS = [{'r': 7}, {'r': 27}, {'r': 43}]


def solve(r):
    t = (1 + math.sqrt(1 + 2 * (r - 3))) / 2
    return 1 - 2 * (3 - t * t)


def check(r):
    g = lambda x: 2 * x * x - 2 * x + 9 - 2 * math.sqrt(x * x - x + 3) - r
    xs = [-20.013 + k / 50 for k in range(2100)]
    total = 0
    for a, b in zip(xs, xs[1:]):
        if g(a) * g(b) < 0:
            for _ in range(60):
                m = (a + b) / 2
                a, b = (m, b) if g(m) * g(a) > 0 else (a, m)
            total += a * a
    return total
