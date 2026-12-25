"""ข้อ 32 — u⃗ × w⃗ = (1, −4, 1) has length 3√2, so v⃗ = (2, −8, 2) and a − b + c = 12.

``len2`` is |v⃗|² = 72. ``check`` solves v⃗ ⊥ u⃗, v⃗ ⊥ w⃗ and picks the direction that makes a right-handed triple."""
import math

PARAMS = {'u': (1, 0, -1), 'w': (2, 1, 2), 'len2': 72}
ANSWER = 12
VARIANTS = [{'len2': 18}, {'u': (1, 2, 0)}, {'w': (1, 3, -1), 'len2': 10}]


def solve(u, w, len2):
    n = (u[1] * w[2] - u[2] * w[1], u[2] * w[0] - u[0] * w[2], u[0] * w[1] - u[1] * w[0])
    return (n[0] - n[1] + n[2]) * math.sqrt(len2 / sum(x * x for x in n))


def check(u, w, len2):
    d = u[0] * w[1] - u[1] * w[0]                        # take c = 1 and solve for a, b
    v = [(-u[2] * w[1] + u[1] * w[2]) / d, (-u[0] * w[2] + u[2] * w[0]) / d, 1.0]
    assert all(abs(sum(x * y for x, y in zip(v, t))) < 1e-12 for t in (u, w))
    det = (u[0] * (w[1] * v[2] - w[2] * v[1]) - u[1] * (w[0] * v[2] - w[2] * v[0]) + u[2] * (w[0] * v[1] - w[1] * v[0]))
    k = math.copysign(math.sqrt(len2 / sum(x * x for x in v)), det)
    return k * (v[0] - v[1] + v[2])
