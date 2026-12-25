"""ข้อ 13 — cos(x/2) comes out: x = 180°, or sin(3x/2 + 45°) = √3/2 with x = 10° and 50°. The sum is 240° = 4π/3.

``k2`` is the 6 under the root. ``check`` looks for sign changes and tests the ends."""
import math

PARAMS = {'k2': 6}
ANSWER = 4 * math.pi / 3
VARIANTS = [{'k2': 5}, {'k2': 3}, {'k2': 2}]


def solve(k2):
    t = math.degrees(math.asin(math.sqrt(k2 / 8)))
    return math.radians(180 + sum((v - 45) / 1.5 for v in (t, 180 - t) if 0 <= (v - 45) / 1.5 < 180))


def check(k2):
    g = lambda x: (math.sin(x) + math.cos(x)) * (1 + 2 * math.cos(x)) - 1 - math.sqrt(k2) * math.cos(x / 2)
    total = sum(x for x in (0, math.pi) if abs(g(x)) < 1e-12)
    xs = [1e-7 + (math.pi - 2e-7) * k / 3000 for k in range(3001)]
    for p, q in zip(xs, xs[1:]):
        if g(p) * g(q) < 0:
            for _ in range(80):
                m = (p + q) / 2
                p, q = (m, q) if g(m) * g(p) > 0 else (p, m)
            total += p
    return total
