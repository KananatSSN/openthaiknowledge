"""ข้อ 16 — with s = a + b + c the condition becomes a² + b² − c² = ab, so cos C = ½ and sin C = √3/2.

3 is ``k``, and the sides a : b are fixed by ``ratio`` for other values of k. ``check`` finds c by bisection."""
import math

PARAMS = {'k': 3, 'ratio': (1, 1)}
ANSWER = math.sqrt(3) / 2
TOL = 1e-7
VARIANTS = [{'ratio': (2, 3)}, {'ratio': (3, 5)}, {'k': 2.8}]


def solve(k, ratio):
    # (s)(a + b + 2c) = k(a + c)(b + c): (k − 2)c² + (k − 3)(a + b)c + kab − (a + b)² = 0
    a, b = ratio
    A, B, C = k - 2, (k - 3) * (a + b), k * a * b - (a + b) ** 2
    c = (-B + math.sqrt(B * B - 4 * A * C)) / (2 * A)
    cos = (a * a + b * b - c * c) / (2 * a * b)
    return math.sqrt(1 - cos * cos)


def check(k, ratio):
    a, b = ratio
    f = lambda c: 1 / (a + c) + 1 / (b + c) - k / (a + b + c)
    lo, hi = abs(a - b) + 1e-9, a + b - 1e-9
    assert f(lo) * f(hi) < 0
    for _ in range(100):
        c = (lo + hi) / 2
        lo, hi = (c, hi) if f(c) * f(lo) > 0 else (lo, c)
    s = (a + b + c) / 2                                   # Heron
    return 2 * math.sqrt(s * (s - a) * (s - b) * (s - c)) / (a * b)
