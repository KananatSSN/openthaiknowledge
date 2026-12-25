"""ข้อ 22 — z̄ = 1/z gives 2 Im z = −|z + 2|, so (2 Re z + 1)² = 0 and z = −½ − (√3/2)i only: |−√3/2 + (5/2)i|² = 7.

``d`` is the 2 of |z + 2|. ``check`` turns z round the circle."""
import cmath
import math

PARAMS = {'d': 2}
ANSWER = 7
TOL = 1e-5
VARIANTS = [{'d': 0}, {'d': 1.5}, {'d': 0.5}]


def solve(d):
    # 4 sin² = 1 + d² + 2d·cos, with sin ≤ 0
    root = math.sqrt(48 - 12 * d * d)
    cos = {(-2 * d + root) / 8, (-2 * d - root) / 8}
    u = complex(sum(cos), -sum(math.sqrt(1 - c * c) for c in cos))
    return abs(u * math.sqrt(3) + 4j) ** 2


def check(d):
    def g(t):
        z = cmath.exp(1j * t)
        return abs(z * z + 1j * z * abs(z + d) - 1)
    T = [0.0037 + k * math.pi / 1000 for k in range(2002)]
    u = 0
    for a, b, c in zip(T, T[1:], T[2:]):
        if g(b) <= g(a) and g(b) < g(c):
            for _ in range(100):
                p, q = a + (c - a) / 3, c - (c - a) / 3
                a, c = (p, c) if g(p) > g(q) else (a, q)
            if g(a) < 1e-9:
                u += cmath.exp(1j * a)
    return abs(u * math.sqrt(3) + 4j) ** 2
