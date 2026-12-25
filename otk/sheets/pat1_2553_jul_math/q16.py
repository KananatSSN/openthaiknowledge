"""ข้อ 16 — |u⃗| = 2 and |u⃗ + v⃗|² = 2(4 + 9) − 16 = 10.

``v`` and ``gap`` are the 3 and 4. ``check`` turns v⃗ until the distance is right."""
import math

PARAMS = {'v': 3, 'gap': 4}
ANSWER = math.sqrt(10)
TOL = 1e-7
VARIANTS = [{'gap': 3}, {'v': 5}, {'v': 2, 'gap': 1}]


def solve(v, gap):
    return math.sqrt(2 * (4 + v * v) - gap * gap)


def check(v, gap):
    u = (1.0, math.sqrt(3))
    base = math.atan2(u[1], u[0])
    lo, hi = 0.0, math.pi
    for _ in range(200):
        t = (lo + hi) / 2
        w = (v * math.cos(base + t), v * math.sin(base + t))
        lo, hi = (t, hi) if math.dist(u, w) < gap else (lo, t)
    return math.hypot(u[0] + w[0], u[1] + w[1])
