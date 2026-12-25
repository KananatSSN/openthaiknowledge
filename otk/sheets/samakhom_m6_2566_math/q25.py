"""ข้อ 25 — the product is −(sin 3x + cos 3x)/4, so sin(3x + 45°) = −√3/2: x = 65° and 85°, together 150° = 5π/6.

``k`` is the 6 of √6/8. ``check`` looks for sign changes in the printed equation."""
import math

PARAMS = {'k': 6}
ANSWER = 5 * math.pi / 6
VARIANTS = [{'k': 5}, {'k': 2}, {'k': 7}]


def solve(k):
    t = math.degrees(math.asin(math.sqrt(k / 8)))
    return math.radians(sum((v - 45) / 3 for v in (180 + t, 360 - t) if 0 <= (v - 45) / 3 <= 90))


def check(k):
    s, c = math.sin, math.cos
    g = lambda x: (s(x) - c(x)) * (s(x) - c(2 * math.pi / 3 + x)) * (s(x) - c(2 * math.pi / 3 - x)) - math.sqrt(k) / 8
    xs = [math.pi / 2 * j / 3000 for j in range(3001)]
    total = 0
    for a, b in zip(xs, xs[1:]):
        if g(a) * g(b) < 0:
            for _ in range(80):
                m = (a + b) / 2
                a, b = (m, b) if g(m) * g(a) > 0 else (a, m)
            total += a
    return total
