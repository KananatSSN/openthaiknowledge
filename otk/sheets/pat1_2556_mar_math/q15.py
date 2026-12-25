"""ข้อ 15 — ก: u⃗ × v⃗ = 3i⃗ − 3k⃗, so a + b + c = 0. ข: |u⃗||v⃗| = √5·3/√5 = 3 = u⃗·v⃗, so the angle is 0°, not 60°. Both are wrong.

``sum`` is the 1 claimed in ก, ``dot`` the 3 (u⃗·v⃗) and ``angle`` the 60. ``check`` uses multiples of the cross product and
turns v⃗ until the product fits."""
import math

PARAMS = {'sum': 1, 'dot': 3, 'angle': 60}
ANSWER = 'ไม่มี'
VARIANTS = [{'sum': 0}, {'dot': 1.5}, {'sum': 0, 'angle': 0}]


def solve(sum, dot, angle):
    return ('ก' if sum == 0 else '') + ('ข' if abs(dot / 3 - math.cos(math.radians(angle))) < 1e-12 else '') or 'ไม่มี'


def check(sum, dot, angle):
    u, v = (1, 2, 1), (1, -1, 1)
    w = (u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0])
    first = all(t * (w[0] + w[1] + w[2]) == sum for t in (1, -2, 5))
    start = math.atan2(1, 2)
    lo, hi = 0.0, math.pi
    for _ in range(100):
        t = (lo + hi) / 2
        value = 3 / math.sqrt(5) * (2 * math.cos(start + t) + math.sin(start + t))
        lo, hi = (t, hi) if value > dot else (lo, t)
    return ('ก' if first else '') + ('ข' if abs(math.degrees(lo) - angle) < 1e-5 else '') or 'ไม่มี'
