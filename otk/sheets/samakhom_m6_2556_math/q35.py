"""ข้อ 35 — A is the ten 10th roots of 1 (f = 10⁵) or 0 with the nine 9th roots (f = 9^4.5 = 19683): together 119683.

``n`` is the 10. ``check`` multiplies the distances."""
import cmath
import math

PARAMS = {'n': 10}
ANSWER = 119683
TOL = 1e-4
VARIANTS = [{'n': 3}, {'n': 5}, {'n': 8}]


def solve(n):
    return n ** (n / 2) + (n - 1) ** ((n - 1) / 2)


def check(n):
    ring = lambda k: [cmath.exp(2j * math.pi * j / k) for j in range(k)]
    out = 0
    for A in (ring(n), [0] + ring(n - 1)):
        near = lambda z: any(abs(z - a) < 1e-9 for a in A)
        assert all(near(z * w) for z in A for w in A)
        out += math.prod(abs(A[i] - A[j]) for i in range(n) for j in range(i))
    return out
