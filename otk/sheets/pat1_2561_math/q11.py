"""ข้อ 11 — (b + a)·(b − a) = |b|² − |a|² = 10 with |a|² = 6 gives |b| = 4, so |a × b| = √6 · 4 · sin 60° = 6√2 ∈ (8, 10].

``check`` builds a vector b of that length at the given angle to a and takes the cross product by components."""
import math

PARAMS = {'a': (1, 1, -2), 'diff': 10, 'angle': 60}
ANSWER = 6 * math.sqrt(2)
VARIANTS = [{'angle': 30}, {'diff': 3, 'a': (2, 0, 1)}, {'a': (1, 2, 2), 'diff': 7, 'angle': 135}]


def solve(a, diff, angle):
    n = sum(x * x for x in a)
    return math.sqrt(n * (n + diff)) * math.sin(math.radians(angle))


def cross(u, v):
    return (u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0])


def check(a, diff, angle):
    unit = lambda v: [x / math.hypot(*v) for x in v]
    along, side = unit(a), unit(cross(a, (0.3, -0.7, 0.2)))
    size = math.sqrt(diff + math.hypot(*a) ** 2)
    c, s = math.cos(math.radians(angle)), math.sin(math.radians(angle))
    b = [size * (c * p + s * q) for p, q in zip(along, side)]
    dot = sum((x + y) * (x - y) for x, y in zip(b, a))
    assert abs(dot - diff) < 1e-9
    return math.hypot(*cross(a, b))
