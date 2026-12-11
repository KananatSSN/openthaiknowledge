"""ข้อ 4 — tan θ = |u × v|/(u · v) = 1/√3, so θ = 30° and sin²θ = 1/4.

``dot`` = u · v, ``cross`` = |u × v|; sin²θ = cross²/(cross² + dot²). ``check`` builds two actual vectors with that dot
and cross product and measures the angle."""
import math

PARAMS = {'dot': math.sqrt(3), 'cross': 1}
ANSWER = 0.25
TOL = 1e-9
VARIANTS = [{'dot': 1, 'cross': 1}, {'dot': -1, 'cross': math.sqrt(3)}, {'dot': 2, 'cross': 0.5}]


def solve(dot=math.sqrt(3), cross=1):
    return cross ** 2 / (cross ** 2 + dot ** 2)


def check(dot=math.sqrt(3), cross=1):
    u = (2.0, 0.0, 0.0)
    v = (dot / 2, cross / 2, 0.0)          # u·v = dot, |u × v| = 2·(cross/2) = cross
    w = (u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0])
    assert abs(sum(p * q for p, q in zip(u, v)) - dot) < 1e-12
    assert abs(math.sqrt(sum(t * t for t in w)) - cross) < 1e-12
    theta = math.acos(dot / (math.hypot(*u) * math.hypot(*v)))
    return math.sin(theta) ** 2
