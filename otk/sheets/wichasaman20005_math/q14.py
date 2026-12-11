"""ข้อ 14 — (u + v) × (u − v) = −2(u × v), so |u × v| = |2i − 4j + √5k|/2 = 5/2 and |3u × 3v| = 9·5/2 = 45/2.

``w`` = (u + v) × (u − v), ``k`` the scale. ``check`` builds explicit u ⊥ w and v = −(w × u)/(2|u|²), confirms
(u + v) × (u − v) = w, and measures |ku × kv|."""
import math

PARAMS = {'w': (2, -4, math.sqrt(5)), 'k': 3}
ANSWER = 22.5
TOL = 1e-9
VARIANTS = [{'w': (1, 2, 2)}, {'w': (0, 3, 4), 'k': 2}, {'w': (6, -2, 3), 'k': 1}]


def solve(w=(2, -4, math.sqrt(5)), k=3):
    return k * k * math.sqrt(sum(t * t for t in w)) / 2


def cross(a, b):
    return (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])


def check(w=(2, -4, math.sqrt(5)), k=3):
    e = (1, 0, 0) if abs(w[0]) < 0.9 * math.sqrt(sum(t * t for t in w)) else (0, 1, 0)
    u = cross(w, e)
    uu = sum(t * t for t in u)
    v = tuple(-t / (2 * uu) for t in cross(w, u))
    s = cross(tuple(a + b for a, b in zip(u, v)), tuple(a - b for a, b in zip(u, v)))
    assert all(abs(a - b) < 1e-9 for a, b in zip(s, w))
    c = cross(tuple(k * t for t in u), tuple(k * t for t in v))
    return math.sqrt(sum(t * t for t in c))
