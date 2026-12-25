"""ข้อ 34 — ∠A = 3∠B means bc² = (a − b)²(a + b); with a = 10 only b = 8, c = 3 fits: 21.

``a`` is the 10. The answer lists the possible perimeters. ``check`` measures the angles of every triangle."""
import math

PARAMS = {'a': 10}
ANSWER = (21,)
VARIANTS = [{'a': 20}, {'a': 30}, {'a': 48}]


def solve(a):
    out = []
    for b in range(1, a):
        q, r = divmod((a - b) ** 2 * (a + b), b)
        c = math.isqrt(q)
        if r == 0 and c * c == q and c <= a < b + c:
            out.append(a + b + c)
    return tuple(sorted(out))


def check(a):
    angle = lambda x, y, z: math.acos((y * y + z * z - x * x) / (2 * y * z))
    return tuple(sorted(a + b + c for b in range(1, a + 1) for c in range(1, a + 1)
                        if b + c > a and abs(angle(a, b, c) - 3 * angle(b, c, a)) < 1e-9))
