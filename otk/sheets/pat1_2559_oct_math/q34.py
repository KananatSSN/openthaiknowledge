"""ข้อ 34 — 1 − 2s² + s = 1 gives sin x = 0 or ½: x = π, π/6, 5π/6, adding to θ = 2π; cos 2π − cos(2π/3) = 1.5.

The equation is cos 2x + k sin x = rhs (tan 225° = 1). ``check`` finds the points of (0, 2π) where the difference comes
down to 0, touching roots included."""
import math

PARAMS = {'k': 1, 'rhs': 1}
ANSWER = 1.5
TOL = 1e-6
VARIANTS = [{'rhs': 0}, {'k': -1}, {'rhs': -2}]


def solve(k, rhs):
    d = math.sqrt(k * k + 8 * (1 - rhs))
    total = 0.0
    for s in {(k + d) / 4, (k - d) / 4}:
        if abs(s) <= 1:
            xs = {round(math.asin(s) % (2 * math.pi), 12), round(math.pi - math.asin(s), 12)}
            total += sum(x for x in xs if 0 < x < 2 * math.pi)
    return math.cos(total) - math.cos(total / 3)


def check(k, rhs):
    g = lambda x: abs(math.cos(2 * x) + k * math.sin(x) - rhs)
    n = 4000
    xs = [2 * math.pi * (j + 0.37) / n for j in range(n)]
    total = 0.0
    for a, b, c in zip(xs, xs[1:], xs[2:]):
        if g(b) <= g(a) and g(b) < g(c):
            for _ in range(80):
                p, q = a + (c - a) / 3, c - (c - a) / 3
                a, c = (a, q) if g(p) < g(q) else (p, c)
            if g((a + c) / 2) < 1e-9:
                total += (a + c) / 2
    return math.cos(total) - math.cos(total / 3)
