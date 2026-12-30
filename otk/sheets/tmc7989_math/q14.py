"""ข้อ 14 — (x² + 6)² − 25x² = 50 gives (x² − 14)(x² + 1) = 0, so the roots are ±√14 and the sum is 28.

``check`` looks for the changes of sign; right is the 50."""
PARAMS = {'right': 50}
ANSWER = 28
TOL = 1e-6
VARIANTS = [{'right': 36}, {'right': 104}]


def solve(right=50):
    # t² − 13t + 36 − right = 0 for t = x²
    root = (169 - 4 * (36 - right)) ** 0.5
    return sum(2 * t for t in ((13 + root) / 2, (13 - root) / 2) if t > 0)


def check(right=50):
    def f(x):
        return (x * x - 5 * x + 6) * (x * x + 5 * x + 6) - right
    total, step = 0.0, 0.01
    for k in range(-1000, 1000):
        lo, hi = k * step + 0.0037, (k + 1) * step + 0.0037
        if f(lo) * f(hi) < 0:
            for _ in range(80):
                mid = (lo + hi) / 2
                lo, hi = (mid, hi) if f(lo) * f(mid) > 0 else (lo, mid)
            total += lo * lo
    return total

