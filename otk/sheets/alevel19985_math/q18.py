"""ข้อ 18 — At 90° |u × v| = |u||v|, while u × v = −(v × u) is not zero and u · v = 0, so only ก holds.

``angle`` is the angle between the vectors. ``check`` tries vectors of several lengths."""
import math

PARAMS = {'angle': 90}
ANSWER = 'ก'
VARIANTS = [{'angle': 0}, {'angle': 180}, {'angle': 60}]


def solve(angle=90):
    if angle == 90:
        return 'ก'
    return 'ข' if angle in (0, 180) else 'ไม่มี'


def check(angle=90):
    def cross(a, b):
        return tuple(a[i - 2] * b[i - 1] - a[i - 1] * b[i - 2] for i in range(3))
    t = math.radians(angle)
    ok = {'ก': True, 'ข': True, 'ค': True}
    for m, n in ((1, 1), (2, 3), (0.5, 7)):
        u = (0.6 * m, 0.8 * m, 0)
        v = tuple(n * (math.cos(t) * a + math.sin(t) * b) for a, b in zip((0.6, 0.8, 0), (0, 0, 1)))
        uv, vu = cross(u, v), cross(v, u)
        ok['ก'] &= abs(math.hypot(*uv) - m * n) < 1e-9
        ok['ข'] &= math.dist(uv, vu) < 1e-9
        ok['ค'] &= abs(sum(a * b for a, b in zip(u, v)) + 1) < 1e-9
    return ', '.join(k for k, good in ok.items() if good) or 'ไม่มี'
