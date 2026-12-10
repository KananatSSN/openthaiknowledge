"""ข้อ 12 — the left side minus 40 factors as (|x − 2| − 5)(|x − 3| + 8); the second factor is positive, so
|x − 2| = 5, x = 7 or −3, and the sum is 4.

The answer is the sum of the solutions of |x − p||x − q| − m|x − q| + k|x − p| = mk. ``check`` scans the
original equation for roots and bisects."""

PARAMS = {'p': 2, 'q': 3, 'm': 5, 'k': 8}
ANSWER = 4
TOL = 1e-8
VARIANTS = [{'p': -1}, {'q': -4, 'm': 3}, {'p': 6, 'q': 1, 'm': 2, 'k': 1}]


def solve(p=2, q=3, m=5, k=8):
    return 2 * p                                      # x = p ± m


def check(p=2, q=3, m=5, k=8):
    f = lambda x: abs(x - p) * abs(x - q) - m * abs(x - q) + k * abs(x - p) - m * k
    roots, x, step = [], -60.0, 0.0007
    while x < 60:
        if f(x) * f(x + step) < 0:
            lo, hi = x, x + step
            for _ in range(80):
                mid = (lo + hi) / 2
                lo, hi = (lo, mid) if f(lo) * f(mid) <= 0 else (mid, hi)
            roots.append(lo)
        x += step
    return sum(roots)
