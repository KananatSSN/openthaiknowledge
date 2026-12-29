"""ข้อ 1 — With t = log₂ x: t/2 + 1/(2t) = √2 gives t = √2 ± 1. The equations give no root in 1, t = ±2 in 2, t = 2 in 3 and t = 8 ± 4√3 in 4.

``check`` scans each equation for roots and puts them into the first."""
from math import sqrt

PARAMS = {'r': sqrt(2)}                         # the right-hand side
ANSWER = '5'
VARIANTS = [{'r': 1.25}]


def _roots(a, b, c):
    d = b * b - 4 * a * c
    return [] if d < 0 else [(-b - sqrt(d)) / (2 * a), (-b + sqrt(d)) / (2 * a)]


def solve(r=sqrt(2)):
    main = _roots(1, -2 * r, 1)
    each = (_roots(4, -2 * sqrt(2), 1), _roots(1, 0, -4), _roots(1, -4, 4), _roots(1, -16, 16))
    return ', '.join(str(i) for i, q in enumerate(each, 1) if q and any(min(abs(t - m) for m in main) < 1e-9 for t in q)) or '5'


def check(r=sqrt(2)):
    F = (lambda t: 2 * t + 1 / (2 * t) - sqrt(2), lambda t: t / 2 - 2 / t, lambda t: t / 2 + 2 / t - 2, lambda t: t / 4 + 4 / t - 4)
    ok = []
    for i, f in enumerate(F, 1):
        T = [k / 64 for k in range(-1280, 1281) if k]
        v = [f(t) for t in T]
        for p, q, a, b in zip(T, T[1:], v, v[1:]):
            if p * q > 0 and a * b <= 0:
                for _ in range(70):
                    m = (p + q) / 2
                    p, q = (m, q) if f(p) * f(m) > 0 else (p, m)
                if abs(q / 2 + 1 / (2 * q) - r) < 1e-9:
                    ok.append(str(i))
                    break
    return ', '.join(ok) or '5'
