"""ข้อ 19 — t = 9a and at² = 1/9 give a = 1/9, t = 1: y = x²/9 has its focus at (0, 9/4).

``check`` bisects for a and tests the claims."""
PARAMS = {'m': 1}                               # M is (t, m/9)
ANSWER = '4'
VARIANTS = [{'m': 8}]


def _list(a):
    t = 9 * a
    M, N = (t, a * t * t), (3, t)
    s = (N[1] - M[1]) / (N[0] - M[0])
    v = (max(abs(4 * x + 9 * y - 21) for x, y in (M, N)) < 1e-9, abs(3 - t / s + 3 / 4) < 1e-9,
         abs(1 / (4 * a) - 1 / 36) < 1e-9, abs(1 / (4 * a) - 9 / 4) < 1e-9)
    return ', '.join(str(i) for i, x in enumerate(v, 1) if x) or 'ไม่มี'


def solve(m=1):
    return _list((m / 729) ** (1 / 3))


def check(m=1):
    lo, hi = 0.0, 10.0
    for _ in range(200):
        a = (lo + hi) / 2
        lo, hi = (a, hi) if a * (9 * a) ** 2 < m / 9 else (lo, a)
    return _list(lo)
