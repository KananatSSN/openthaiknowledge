"""ข้อ 15 — with u = AB⃗, v = BC⃗: (ก) u + v − (u + v) = 0 ✓; (ข) Cauchy–Schwarz ✓; (ค) CA⃗ × BA⃗ = (u + v) × u = −u × v,
so the claim u × v = −u × v fails for a real triangle ✗; (ง) both triple products are 0 (coplanar vectors) ✓: three.

(ก) is read as AB⃗ + BC⃗ + k·CA⃗ = 0 and (ค) as AB⃗ × BC⃗ = s·(CA⃗ × BA⃗); the paper has k = s = 1. ``check`` tests each
statement on random non-collinear points."""
import random

PARAMS = {'k': 1, 's': 1}
ANSWER = 3
VARIANTS = [{'s': -1}, {'k': 2}, {'k': 2, 's': -1}]


def solve(k=1, s=1):
    return 2 + (k == 1) + (s == -1)


def check(k=1, s=1):
    rng = random.Random(11)
    sub = lambda p, q: tuple(b - a for a, b in zip(p, q))          # vector p → q
    cross = lambda a, b: (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])
    dot = lambda a, b: sum(x * y for x, y in zip(a, b))
    ok = [True] * 4
    for _ in range(100):
        A, B, C = (tuple(rng.randint(-9, 9) for _ in range(3)) for _ in range(3))
        AB, BC, CA, BA = sub(A, B), sub(B, C), sub(C, A), sub(B, A)
        if cross(AB, BC) == (0, 0, 0):
            continue
        ok[0] &= all(x + y + k * z == 0 for x, y, z in zip(AB, BC, CA))
        ok[1] &= dot(AB, BC) ** 2 <= dot(AB, AB) * dot(BC, BC)
        ok[2] &= cross(AB, BC) == tuple(s * t for t in cross(CA, BA))
        ok[3] &= dot(AB, cross(BC, CA)) == dot(CA, cross(AB, BC))
    return sum(ok)
