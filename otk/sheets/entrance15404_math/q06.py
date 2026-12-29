"""ข้อ 6 — cos²θ(1 − cos A) = sin² A, so cos θ = ±√2 cos(A/2): 2 leaves out the minus sign.

``check`` finds angles that fit and tests the statements."""
from math import acos, cos, pi, sin, sqrt

PARAMS = {'signs': '+'}                         # the sign in statement 2
ANSWER = '2'
VARIANTS = [{'signs': '±'}]


def solve(signs='+'):
    return '2' if signs == '+' else '5'


def check(signs='+'):
    good = [True] * 4
    for a in (1.8, 2.2, 2.8):                   # both θ and π − θ fit
        lo, hi = 0.0, pi / 2

        def f(t, a=a):
            return 2 * cos(t - a) * cos(t + a) - cos(t) * (cos(t - a) + cos(t + a))
        for _ in range(100):
            m = (lo + hi) / 2
            lo, hi = (m, hi) if f(lo) * f(m) > 0 else (lo, m)
        for t in (lo, pi - lo):
            c, h, k = cos(t), sqrt(2) * cos(a / 2), abs(sin(a)) / sqrt(1 - cos(a))
            v = (abs(c) > 1e-9, abs(c - h) < 1e-9 or (signs == '±' and abs(c + h) < 1e-9),
                 abs(c - 2 * cos(t - a) * cos(t + a) / (cos(t - a) + cos(t + a))) < 1e-9, abs(abs(c) - k) < 1e-9)
            good = [g and x for g, x in zip(good, v)]
    return ', '.join(str(i) for i, g in enumerate(good, 1) if not g) or '5' if acos(0) else None
