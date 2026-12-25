"""ข้อ 47 — f(g(1)) − g(f(1)) = f(3) − g(0) = 8 − 1 = 7.

1 is ``x``. ``check`` expands the two compositions."""
PARAMS = {'x': 1}
ANSWER = 7
VARIANTS = [{'x': 0}, {'x': -2}, {'x': 5}]


def solve(x):
    f, g = (lambda t: t * t - 1), (lambda t: 2 * t + 1)
    return f(g(x)) - g(f(x))


def check(x):
    # (4x² + 4x) − (2x² − 1)
    return 2 * x * x + 4 * x + 1
