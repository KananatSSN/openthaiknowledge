"""ข้อ 14 — (ก) |u × v| = |u||v| sin θ ≤ |u||v| ✓; (ข) u × u = 0 so u × (u + v) = u × v ✓; (ค) sin² + cos² ✓;
(ง) u × v ⊥ v, so (5u × v)·5v = 0, not 25 ✗: three are true.

``k`` is the multiple in (ข) (u × (u + kv) = u × v holds only for k = 1) and ``c4`` the value claimed in (ง).
``check`` tests each statement on random vectors."""
import random

PARAMS = {'k': 1, 'c4': 25}
ANSWER = 3
VARIANTS = [{'c4': 0}, {'k': 2}, {'k': 2, 'c4': 0}]


def solve(k=1, c4=25):
    return 2 + (k == 1) + (c4 == 0)


def check(k=1, c4=25):
    rng = random.Random(7)
    cross = lambda a, b: (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])
    dot = lambda a, b: sum(x * y for x, y in zip(a, b))
    norm2 = lambda a: dot(a, a)
    ok = [True] * 4
    for _ in range(200):
        u = tuple(rng.randint(-5, 5) for _ in range(3))
        v = tuple(rng.randint(-5, 5) for _ in range(3))
        if norm2(cross(u, v)) == 0:
            continue                                   # zero or parallel
        ok[0] &= norm2(cross(u, v)) <= norm2(u) * norm2(v)
        ok[1] &= cross(u, tuple(a + k * b for a, b in zip(u, v))) == cross(u, v)
        ok[2] &= norm2(cross(u, v)) + dot(u, v) ** 2 == norm2(u) * norm2(v)
        ok[3] &= dot(cross(tuple(5 * a for a in u), v), tuple(5 * b for b in v)) == c4
    return sum(ok)
