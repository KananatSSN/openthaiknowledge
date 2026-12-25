"""ข้อ 44 — for the unit vector u = (x, y, z): y = cos 60° = 1/2, (x + y)/√2 = cos 45° gives x = 1/2, and z = 1/√2 > 0.
u·b = 3/2 − 1 + 3 = 3.5.

b = (b₁, b₂, b₃√2). ``check`` turns a unit vector about the y axis at the given angle from j⃗ until its angle with
i⃗ + j⃗ is right, keeping z > 0."""
import math

PARAMS = {'with_a': 45, 'with_j': 60, 'b': (3, -2, 3)}
ANSWER = 3.5
TOL = 1e-8
VARIANTS = [{'with_a': 60}, {'with_a': 90}, {'with_a': 60, 'with_j': 90, 'b': (1, 5, 2)}]


def solve(with_a, with_j, b):
    y = math.cos(math.radians(with_j))
    x = math.sqrt(2) * math.cos(math.radians(with_a)) - y
    z = math.sqrt(1 - x * x - y * y)
    return b[0] * x + b[1] * y + b[2] * math.sqrt(2) * z


def check(with_a, with_j, b):
    t = math.radians(with_j)
    u = lambda s: (math.sin(t) * math.cos(s), math.cos(t), math.sin(t) * math.sin(s))
    angle = lambda s: math.acos((u(s)[0] + u(s)[1]) / math.sqrt(2))
    lo, hi = 1e-12, math.pi - 1e-12                        # z > 0; the angle grows with s
    for _ in range(100):
        s = (lo + hi) / 2
        lo, hi = (s, hi) if angle(s) < math.radians(with_a) else (lo, s)
    x, y, z = u(lo)
    return b[0] * x + b[1] * y + b[2] * math.sqrt(2) * z
