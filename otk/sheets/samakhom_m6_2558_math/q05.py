"""ข้อ 5 — b and c are not parallel, so a·c = ½ and a·b = −½: the angle between a and b is 120°.

``k`` is the ½ of (b + c)/2. ``check`` builds a for three pairs b, c and measures the angle."""
import math

PARAMS = {'k': 0.5}
ANSWER = 120
VARIANTS = [{'k': 0.3}, {'k': 0.6}, {'k': -0.5}]


def solve(k):
    return math.degrees(math.acos(-k))


def check(k):
    dot = lambda p, q: sum(x * y for x, y in zip(p, q))
    out = []
    for deg in (80, 90, 100):
        t = math.radians(deg)
        b, c = (1.0, 0.0, 0.0), (math.cos(t), math.sin(t), 0.0)
        x = -k
        y = (k - x * c[0]) / c[1]
        a = (x, y, math.sqrt(1 - x * x - y * y))
        left = [dot(a, c) * p - dot(a, b) * q for p, q in zip(b, c)]
        assert all(abs(v - k * (p + q)) < 1e-9 for v, p, q in zip(left, b, c))
        cross = math.hypot(a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])
        out.append(math.degrees(math.atan2(cross, dot(a, b))))
    return out[0] if max(out) - min(out) < 1e-9 else None
