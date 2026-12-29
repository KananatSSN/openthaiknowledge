"""ข้อ 11 — The area between a parabola x² + … and its tangents at x = 3 and x = 9 is (9 − 3)³/12.

``check`` integrates f minus each tangent up to their meeting point."""
PARAMS = {'b': 9}
ANSWER = 18
VARIANTS = [{'b': 7}]


def solve(b=9):
    return (b - 3) ** 3 / 12


def check(b=9):
    def f(x):
        return x * x - 10 * x + 25

    def line(t):
        return lambda x: f(t) + (2 * t - 10) * (x - t)
    p, q = line(3), line(b)
    meet = (q(0) - p(0)) / ((p(1) - p(0)) - (q(1) - q(0)))
    total = 0
    for g, lo, hi in ((p, 3, meet), (q, meet, b)):
        m = (lo + hi) / 2
        total += (hi - lo) / 6 * (f(lo) - g(lo) + 4 * (f(m) - g(m)) + f(hi) - g(hi))
    return total
