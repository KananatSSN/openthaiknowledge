"""ข้อ 14 — The hyperbola is (x+4)²/9 − (y−1)²/16 = 1, so C(−4, 1), F(−9, 1) and (y − 1)² = −20(x + 4).

Ax² − By² + Dx + Ey + F = 0; the answer is (h, k, 4p) for (y − k)² = 4p(x − h).
``check`` finds the vertices on y = k and the asymptote slope."""
import math

PARAMS = {'A': 16, 'B': 9, 'D': 128, 'E': 18, 'F': 103}
ANSWER = (-4, 1, -20)
VARIANTS = [{'F': -41}, {'F': -329}, {'A': 9, 'B': 16, 'D': 72, 'E': 32, 'F': -16}]


def solve(A=16, B=9, D=128, E=18, F=103):
    h, k = -D / (2 * A), E / (2 * B)
    rhs = A * h * h - B * k * k - F
    c = math.sqrt(rhs / A + rhs / B)
    return (h, k, -4 * c)


def check(A=16, B=9, D=128, E=18, F=103):
    k = E / (2 * B)
    q = -B * k * k + E * k + F                    # A x² + D x + q = 0 on y = k
    s = math.sqrt(D * D - 4 * A * q)
    x1, x2 = (-D - s) / (2 * A), (-D + s) / (2 * A)
    h, a = (x1 + x2) / 2, (x2 - x1) / 2
    focus = h - math.hypot(a, a * math.sqrt(A / B))
    return (h, k, 4 * (focus - h))
