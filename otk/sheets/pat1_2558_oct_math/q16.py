"""ข้อ 16 — B⃗ is A⃗ turned through 60°: 8 = 16·½ − a·(√3/2) gives a = 0, and b² = 256 − 64 = 192, so (a + b)² = 192.

``xs`` are the 16 and 8. ``check`` scans a, with b from the equal lengths, for the right angle between the vectors."""
import math

PARAMS = {'xs': (16, 8), 'angle': 60}
ANSWER = 192
TOL = 1e-6
VARIANTS = [{'angle': 90}, {'xs': (10, 3)}, {'xs': (12, 5), 'angle': 45}]


def solve(xs, angle):
    c, s = math.cos(math.radians(angle)), math.sin(math.radians(angle))
    a = (xs[0] * c - xs[1]) / s
    return (a + xs[0] * s + a * c) ** 2


def check(xs, angle):
    p, q = xs
    found = []
    for sign in (1, -1):
        b_of = lambda a, sign=sign: sign * math.sqrt(p * p + a * a - q * q)
        g = lambda a: (p * q + a * b_of(a)) / (p * p + a * a) - math.cos(math.radians(angle))
        ks = [-80 + k / 20 + 0.0007 for k in range(3200)]
        for u, v in zip(ks, ks[1:]):
            if g(u) * g(v) < 0:
                for _ in range(60):
                    m = (u + v) / 2
                    u, v = (m, v) if g(m) * g(u) > 0 else (u, m)
                found.append((u + b_of(u)) ** 2)
    return found[0] if found and max(found) - min(found) < 1e-6 else None
