"""ข้อ 10 — c = 1, 2a + b = 2 and a/3 + b/2 + c = 0 give f′(x) = 3x² − 4x + 1, so the local maximum is at x = 1/3:
f(1/3) = 31/27.

f(0) = f0, f(1) = f1, f′(0) = s, f″(1) = k. ``check`` fits a from two trial values and climbs to the maximum."""
import math

PARAMS = {'f0': 1, 'f1': 1, 's': 1, 'k': 2}
ANSWER = 31 / 27
VARIANTS = [{'f0': 2, 'f1': 2}, {'f1': 0}, {'s': 2}, {'f0': 3, 'f1': 1, 'k': 1}]


def solve(f0, f1, s, k):
    a = 1.5 * (k / 2 + s - (f1 - f0))
    b = k - 2 * a
    x = (-b - math.sqrt(b * b - 4 * a * s)) / (2 * a)
    return a * x ** 3 / 3 + b * x * x / 2 + s * x + f0


def check(f0, f1, s, k):
    F = lambda a: (lambda x: a * x ** 3 / 3 + (k - 2 * a) * x * x / 2 + s * x + f0)
    y0, y1 = F(0)(1), F(1)(1)
    f = F((f1 - y0) / (y1 - y0))
    assert abs(f(1) - f1) < 1e-12
    xs = [-20 + i / 200 for i in range(8001)]
    peaks = [i for i in range(1, 8000) if f(xs[i]) >= f(xs[i - 1]) and f(xs[i]) > f(xs[i + 1])]
    assert len(peaks) == 1
    lo, hi = xs[peaks[0] - 1], xs[peaks[0] + 1]
    for _ in range(100):
        p, q = lo + (hi - lo) / 3, hi - (hi - lo) / 3
        lo, hi = (p, hi) if f(p) < f(q) else (lo, q)
    return f((lo + hi) / 2)
