"""ข้อ 14 — f(g(u)) = u; with the −2 outside f the limit is that of (x² + x − 2)/(x − 1) = x + 2, i.e. 3.

As printed, −2 sits inside f and the limit does not exist; ``check`` inverts f by bisection for the intended reading."""
PARAMS = {'b': 1}
ANSWER = 3
VARIANTS = [{'b': 4}]
TOL = 1e-4


def solve(b=1):
    return 2 + b


def check(b=1):
    def f(x):
        return x ** 3 + 2 * x - 3

    def g(y):
        lo, hi = -10.0, 10.0
        for _ in range(100):
            m = (lo + hi) / 2
            lo, hi = (m, hi) if f(m) < y else (lo, m)
        return lo
    h = 1e-4
    ends = [(f(g(x * x + b * x)) - (1 + b)) / (x - 1) for x in (1 - h, 1 + h)]
    return sum(ends) / 2
