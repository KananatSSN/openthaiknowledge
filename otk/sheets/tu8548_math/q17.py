"""ข้อ 17 — with u = x² − 15x the equation becomes −156u + 2842 = −116u + 1482, so u = 34 and x = −2 or 17: 2a + b = 13.

The answer is 2a + b. ``check`` finds the roots numerically."""

from fractions import Fraction

PARAMS = {'c': (19, 39, 49), 'lin': 15}
ANSWER = 13
VARIANTS = [{'c': (19, 39, 50)}, {'lin': 13}, {'c': (10, 30, 40), 'lin': 5}]
TOL = 1e-6


def solve(c=(19, 39, 49), lin=15):
    import math
    c1, c2, c3 = c
    # (2u - c1 - c2)(u - c3) = 2(u - c1)(u - c2)  ->  linear in u
    a_ = -2 * c3 - (c1 + c2) + 2 * (c1 + c2)
    b_ = (c1 + c2) * c3 - 2 * c1 * c2
    u = Fraction(-b_, a_)
    d = lin * lin + 4 * u
    x1, x2 = (lin - math.sqrt(d)) / 2, (lin + math.sqrt(d)) / 2
    v = 2 * x1 + x2
    return int(round(v)) if abs(v - round(v)) < 1e-6 else v


def check(c=(19, 39, 49), lin=15):
    def f(x):
        ds = [x * x - lin * x - k for k in c]
        if min(abs(d) for d in ds) < 1e-12:
            return float("inf")
        return 1 / ds[0] + 1 / ds[1] - 2 / ds[2]
    roots = []
    xs = [-100 + i * 0.001 for i in range(200001)]
    for a, b in zip(xs, xs[1:]):
        fa, fb = f(a), f(b)
        if fa * fb < 0 and abs(fa) < 1e3 and abs(fb) < 1e3:
            for _ in range(60):
                m = (a + b) / 2
                if f(a) * f(m) <= 0:
                    b = m
                else:
                    a = m
            if abs(f(a)) < 1e-6:
                roots.append(a)
    a, b = roots[0], roots[-1]
    v = 2 * a + b
    return int(round(v)) if abs(v - round(v)) < 1e-6 else v
