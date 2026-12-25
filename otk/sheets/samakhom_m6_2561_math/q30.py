"""ข้อ 30 — with logs, r = log y/log x satisfies r² = r + 2 and x + y = αr: r = 2, y = x² and x² + x = 2α; or x = y = 1.

``alpha`` is an example, with x = (−1 + √(8α + 1))/2. The answer lists (x, y) from the smallest x. ``check`` finds r and then x by
bisection."""
import math

PARAMS = {'alpha': 3}
ANSWER = ((1, 1), (2, 4))
VARIANTS = [{'alpha': 6}, {'alpha': 0.5}, {'alpha': 10}]


def solve(alpha):
    root = math.sqrt(8 * alpha + 1)
    return tuple(sorted(((1, 1), ((root - 1) / 2, (4 * alpha + 1 - root) / 2))))


def check(alpha):
    out = [(1, 1)]                                        # log x = 0 gives log y = 0
    g = lambda r: alpha * r * r - 2 * alpha - alpha * r   # (x + y)·log y = 2α·log x + α·log y, with x + y = αr
    rs = [0.00137 + k / 100 for k in range(1000)]
    for a, b in zip(rs, rs[1:]):
        if g(a) * g(b) < 0:
            for _ in range(80):
                m = (a + b) / 2
                a, b = (m, b) if g(m) * g(a) > 0 else (a, m)
            lo, hi = -50.0, 50.0
            for _ in range(200):
                t = (lo + hi) / 2
                lo, hi = (t, hi) if math.exp(t) + math.exp(a * t) < alpha * a else (lo, t)
            x, y = math.exp(lo), math.exp(a * lo)
            assert abs((x + y) * math.log(x) - alpha * math.log(y)) < 1e-6
            assert abs((x + y) * math.log(y) - 2 * alpha * math.log(x) - alpha * math.log(y)) < 1e-6
            out.append((x, y))
    return tuple(sorted(out))
