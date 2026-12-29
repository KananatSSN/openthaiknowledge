"""ข้อ 26 — v·w = 2, u·v = −2√2 and u·w = −2√2, so (v − u)·(v − w) = 4 − 2 + 2√2 − 2√2 = 2.

``uv`` is the 135° of (ก). ``check`` builds the three vectors in space."""
import math

PARAMS = {'uv': 135}
ANSWER = 2
VARIANTS = [{'uv': 120}, {'uv': 100}, {'uv': 90}]


def solve(uv=135):
    u_w = -math.sqrt(16 - 8)                     # |u × w|² + (u·w)² = 16, obtuse
    v_w = (4 + 4 - 4) / 2
    return 4 - v_w - 4 * math.cos(math.radians(uv)) + u_w


def check(uv=135):
    def cos(d):
        return math.cos(math.radians(d))
    v, w = (2, 0, 0), (1, math.sqrt(3), 0)
    assert abs(math.dist(v, w) - 2) < 1e-9
    x = 2 * cos(uv)                              # u·v = 2x and u·w = x + √3y
    y = (4 * cos(135) - x) / math.sqrt(3)
    u = (x, y, math.sqrt(4 - x * x - y * y))
    return sum((a - b) * (a - c) for a, b, c in zip(v, u, w))
