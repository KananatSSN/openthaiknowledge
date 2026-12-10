"""ข้อ 20.1 — f = x³/3 + x²/2 − 2x: f′ = x² + x − 2 = (x + 2)(x − 1), critical points x = −2 and x = 1.

The answer is the critical points for f = x³/3 + px²/2 + qx. ``check`` scans f′ numerically."""

PARAMS = {'p': 1.0, 'q': -2.0}
ANSWER = (-2.0, 1.0)
VARIANTS = [{'q': -6.0}, {'p': -1.0}, {'p': 3.0, 'q': 2.0}]
TOL = 1e-6


def solve(p=1.0, q=-2.0):
    import math
    d = p * p - 4 * q
    r = math.sqrt(d)
    a, b = (-p - r) / 2, (-p + r) / 2
    return (a, b)


def check(p=1.0, q=-2.0):
    f = lambda x: x ** 3 / 3 + p * x * x / 2 + q * x
    from otk.sheets.buu73217_math._num import deriv
    df = lambda x: deriv(f, x)
    roots = []
    grid = [i / 100 for i in range(-5000, 5001)]
    for u, w in zip(grid, grid[1:]):
        if abs(df(u)) < 1e-9:
            roots.append(u)
        elif df(u) * df(w) < 0 and abs(df(w)) >= 1e-9:
            lo, hi = u, w
            for _ in range(80):
                m = (lo + hi) / 2
                lo, hi = (m, hi) if df(lo) * df(m) > 0 else (lo, m)
            roots.append(round((lo + hi) / 2, 9))
    out = []
    for r in sorted(roots):
        if not out or r - out[-1] > 1e-6:
            out.append(r)
    roots = out
    return tuple(roots)
