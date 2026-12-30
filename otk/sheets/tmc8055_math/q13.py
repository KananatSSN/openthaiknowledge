"""ข้อ 13 — 18x³ + 27x² + 2x + 3 = (9x² + 1)(2x + 3), so the only real root is −1.5.

``check`` finds the sign changes; b is the constant 3 and 9b the coefficient of x²."""
PARAMS = {'b': 3}
ANSWER = -1.5
TOL = 1e-6
VARIANTS = [{'b': 5}]


def solve(b=3):
    return -b / 2


def check(b=3):
    def f(x):
        return 18 * x ** 3 + 9 * b * x * x + 2 * x + b
    total, x = 0.0, -10.05
    while x < 10:
        lo, hi = x, x + 0.1
        if f(lo) * f(hi) < 0:
            for _ in range(80):
                mid = (lo + hi) / 2
                lo, hi = (mid, hi) if f(lo) * f(mid) > 0 else (lo, mid)
            total += lo
        x += 0.1
    return total

