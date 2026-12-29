"""ข้อ 28 — (2a + b − 4)/3 = (8 − 3b)/5 and a + 4b + 6 = 0 give a = 10, b = −4, so a + b = 6.

s = (a, b, 2) makes equal angles with u and v and is perpendicular to w.
``check`` takes s along w × (u/|u| − v/|v|)."""
import math

PARAMS = {'u': (2, 1, -2), 'v': (0, -3, 4), 'w': (1, 4, 3)}
ANSWER = 6
VARIANTS = [{'w': (2, 1, 1)}, {'u': (1, 2, 2)}, {'u': (3, 0, 4), 'v': (2, -2, 1), 'w': (1, -1, 2)}]


def solve(u=(2, 1, -2), v=(0, -3, 4), w=(1, 4, 3)):
    m = [p / math.hypot(*u) - q / math.hypot(*v) for p, q in zip(u, v)]
    d = m[0] * w[1] - m[1] * w[0]                # Cramer on m·s = 0, w·s = 0 with third part 2
    a = (-2 * m[2] * w[1] + 2 * w[2] * m[1]) / d
    b = (-2 * w[2] * m[0] + 2 * m[2] * w[0]) / d
    return a + b


def check(u=(2, 1, -2), v=(0, -3, 4), w=(1, 4, 3)):
    m = [p / math.hypot(*u) - q / math.hypot(*v) for p, q in zip(u, v)]
    s = (w[1] * m[2] - w[2] * m[1], w[2] * m[0] - w[0] * m[2], w[0] * m[1] - w[1] * m[0])
    s = [x * 2 / s[2] for x in s]
    cos = [sum(p * q for p, q in zip(s, t)) / math.hypot(*t) for t in (u, v)]
    assert math.isclose(*cos, abs_tol=1e-9)
    return s[0] + s[1]
