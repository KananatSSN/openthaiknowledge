"""ข้อ 20 — u + v = (3, 4) and u − v = (−1, 2): 5/(5√5).

``check`` uses the lengths of u and v and the cosine rule."""
from math import hypot, sqrt

PARAMS = {'v': (2, 1)}
ANSWER = 0.4472135954999579
VARIANTS = [{'v': (2, 0)}, {'v': (3, 0)}]


def solve(v=(2, 1)):
    s, d = (1 + v[0], 3 + v[1]), (1 - v[0], 3 - v[1])
    return (s[0] * d[0] + s[1] * d[1]) / (hypot(*s) * hypot(*d))


def check(v=(2, 1)):
    # sides |u + v| and |u − v| with third side 2v
    uu, vv, uv = 10, v[0] ** 2 + v[1] ** 2, v[0] + 3 * v[1]
    a, b = sqrt(uu + vv + 2 * uv), sqrt(uu + vv - 2 * uv)
    return (a * a + b * b - 4 * vv) / (2 * a * b)
