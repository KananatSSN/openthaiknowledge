"""ข้อ 17 — 5 + 6a·b − 8 = 0 gives a·b = ½; the third side is |a − b| = 1 or, with b turned round, |a + b| = √3. The most is 2 + √3.

``n`` holds the numbers 1, 2, 5, −4. ``check`` turns b until the two vectors are perpendicular."""
import math

PARAMS = {'n': (1, 2, 5, -4)}
ANSWER = 2 + math.sqrt(3)
VARIANTS = [{'n': (1, 3, 7, -2)}, {'n': (2, 1, 1, -3)}, {'n': (1, 2, 4, -1)}]


def solve(n):
    p, q, r, s = n
    dot = -(p * r + q * s) / (p * s + q * r)
    return 2 + math.sqrt(2 + 2 * abs(dot))


def check(n):
    p, q, r, s = n
    b = lambda t: (math.cos(t), math.sin(t))
    g = lambda t: (p + q * b(t)[0]) * (r + s * b(t)[0]) + q * s * b(t)[1] ** 2
    lo, hi = 0.0, math.pi
    for _ in range(100):
        t = (lo + hi) / 2
        lo, hi = (t, hi) if g(t) * g(0.0) > 0 else (lo, t)
    x, y = b(lo)
    return 2 + max(math.hypot(1 - x, y), math.hypot(1 + x, y))
