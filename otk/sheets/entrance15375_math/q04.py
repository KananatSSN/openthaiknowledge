"""ข้อ 4 — f(x) = x² − 1/x + 1, so f(−1/2) = 13/4 and f′(−1/2) = 3.

The same constant is used for x < 0, as the question intends. ``check`` measures the slope of f and tests f(1)."""
PARAMS = {'start': 1, 'at': -0.5}
ANSWER = 6.25
VARIANTS = [{'start': 3}, {'at': -1}]
TOL = 1e-6


def solve(start=1, at=-0.5):
    return at * at - 1 / at + start + 2 * at + 1 / at ** 2


def check(start=1, at=-0.5):
    def f(x):
        return (x ** 3 + start * x - 1) / x
    h = 1e-5
    assert f(1) == start
    return f(at) + (f(at + h) - f(at - h)) / (2 * h)
