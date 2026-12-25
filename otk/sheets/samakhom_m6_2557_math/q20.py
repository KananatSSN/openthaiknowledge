"""ข้อ 20 — (log x)²/4 = 4, so log x = ±4: x = 10⁴ or 10⁻⁴.

``e`` is the 4 of 10000 = 10⁴. The answer is the two values of log x. ``check`` uses bisection on the printed left side."""
import math

PARAMS = {'e': 4}
ANSWER = (-4, 4)
VARIANTS = [{'e': 1}, {'e': 9}, {'e': 2}]


def solve(e):
    return -2 * math.sqrt(e), 2 * math.sqrt(e)


def check(e):
    def left(t):
        x = 10.0 ** t
        return math.sqrt(x ** math.log10(math.sqrt(x)))

    def root(far):
        lo, hi = 0.0, far
        for _ in range(100):
            t = (lo + hi) / 2
            lo, hi = (t, hi) if left(t) < 10 ** e else (lo, t)
        return lo
    return root(-10.0), root(10.0)
