"""ข้อ 4 — (v × u)·w = u·(w × v) = −u·(v × w) = −(2 + 2 − 12) = 8.

``check`` builds actual v, w with v × w = c (v ⊥ c, w = (c × v)/|v|²) and computes (v × u)·w directly."""

PARAMS = {'u': (2, 1, -3), 'c': (1, 2, 4)}
ANSWER = 8
TOL = 1e-9
VARIANTS = [{'u': (1, 1, 1)}, {'c': (0, 3, -1)}, {'u': (4, -2, 5), 'c': (2, 2, 1)}]


def solve(u=(2, 1, -3), c=(1, 2, 4)):
    return -sum(a * b for a, b in zip(u, c))


def cross(a, b):
    return (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])


def check(u=(2, 1, -3), c=(1, 2, 4)):
    e = (1, 0, 0) if c[1] or c[2] else (0, 1, 0)
    v = cross(c, e)                                  # v ⊥ c
    vv = sum(t * t for t in v)
    w = tuple(t / vv for t in cross(c, v))
    assert all(abs(p - q) < 1e-9 for p, q in zip(cross(v, w), c))
    return sum(p * q for p, q in zip(cross(v, u), w))
