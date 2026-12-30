"""ข้อ 5 — y = −(x + 2)² − 1. The answer is the option number.

``check`` tests three points of every graph; b is the coefficient of x."""
PARAMS = {'b': -4}
ANSWER = 1
VARIANTS = [{'b': 4}]


def solve(b=-4):
    return {-2: 1, 2: 2}[b // 2]


def check(b=-4):
    graphs = ((-2, -1, -5), (2, -1, -5), (2, -1, 5), (-2, -1, 5), (-2, 1, -5))

    def f(x):
        return -x * x + b * x - 5
    ok = [k for k, (h, v, c) in enumerate(graphs, 1) if f(h) == v and f(0) == c and f(2 * h) == c]
    return ok[0] if len(ok) == 1 else None

