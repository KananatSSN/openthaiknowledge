"""ข้อ 13 — squaring gives (|a|² − |b|²)(|z|² − 1) = 0, so |z| = 1.

``a`` and ``b`` are any two numbers (real, imaginary). ``check`` looks for |z| in several directions."""
import cmath
import math

PARAMS = {'a': (2, 1), 'b': (1, -3)}
ANSWER = 1
VARIANTS = [{'a': (0, 5)}, {'b': (0, 0)}, {'a': (0.3, 0.1)}]


def solve(a, b):
    p, q = a[0] ** 2 + a[1] ** 2, b[0] ** 2 + b[1] ** 2
    # p·r² + q = q·r² + p; the terms with the angle cancel
    return math.sqrt((p - q) / (p - q))


def check(a, b):
    a, b = complex(*a), complex(*b)
    out = []
    for t in (0.0, 1.0, 2.5, 4.0):
        g = lambda r: abs(a * cmath.rect(r, t) + b) - abs(b.conjugate() * cmath.rect(r, t) + a.conjugate())
        lo, hi = 0.0, 50.0
        assert g(lo) * g(hi) < 0
        for _ in range(100):
            m = (lo + hi) / 2
            lo, hi = (m, hi) if g(m) * g(0.0) > 0 else (lo, m)
        out.append(lo)
    return out[0] if max(out) - min(out) < 1e-9 else None
