"""ข้อ 6 — f² − f + 2 = 3f² − 2f + 1 has the positive root f = 1; g(1) − f(1) = 2 − 1 = 1.

``check`` finds f by bisection and works out the four values."""
PARAMS = {'last': 2}                            # the value claimed for g − f
ANSWER = '4'
VARIANTS = [{'last': 1}]


def solve(last=2):
    return 'ไม่มี' if last == 1 else '4'


def check(last=2):
    def g(x):
        return x * x - x + 2
    lo, hi = 0.0, 10.0
    for _ in range(100):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if 3 * m * m - 2 * m + 1 < g(m) else (lo, m)
    f = lo
    t = (g(f) - 2, g(1) * f - 2, g(1) / f - 2, g(1) - f - last)
    return ', '.join(str(i) for i, v in enumerate(t, 1) if abs(v) > 1e-9) or 'ไม่มี'
