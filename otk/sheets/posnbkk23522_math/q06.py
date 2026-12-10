"""ข้อ 6 — with t = x², t² − at + 2025 − 135a/4 = 0 needs two distinct positive roots: a > 0, 2025 − 135a/4 > 0 (a < 60) and
a² + 135a − 8100 > 0 (a > 45): a ∈ (45, 60).

The answer is the open interval (lo, hi) for x⁴ − ax² − ka + c = 0. ``check`` counts real roots with numpy and bisects the ends."""

from fractions import Fraction

PARAMS = {'k': (135, 4), 'c': 2025}
ANSWER = (45.0, 60.0)
VARIANTS = [{'c': 900}, {'k': (60, 1), 'c': 3600}, {'k': (25, 1)}]
TOL = 1e-5


def solve(k=(135, 4), c=2025):
    import math
    k = Fraction(*k)
    hi = c / k
    lo = -2 * k + 2 * math.sqrt(k * k + c)
    return (float(lo), float(min(hi, 10 ** 9)))


def check(k=(135, 4), c=2025):
    import numpy as np
    kk = k[0] / k[1]
    def four(a):
        r = np.roots([1, 0, -a, 0, -kk * a + c])
        real = sorted(x.real for x in r if abs(x.imag) < 1e-7)
        return len(real) == 4 and min(b - a_ for a_, b in zip(real, real[1:])) > 1e-9
    grid = [i / 10 for i in range(1, 20001)]
    inside = [a for a in grid if four(a)]
    def edge(a0, a1):
        for _ in range(60):
            m = (a0 + a1) / 2
            a0, a1 = (m, a1) if four(m) == four(a0) else (a0, m)
        return (a0 + a1) / 2
    lo = edge(inside[0] - 0.1, inside[0])
    hi = edge(inside[-1], inside[-1] + 0.1)
    return (round(lo, 6), round(hi, 6))
