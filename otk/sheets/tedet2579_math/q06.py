"""ข้อ 6 — 2(2x − 8y) + 6y − 8x = −4x − 10y.

``check`` puts in (1, 0) and (0, 1); k is the 5."""
PARAMS = {'k': 5}
ANSWER = 40
VARIANTS = [{'k': 3}]


def solve(k=5):
    return (2 * 2 - 8) * (2 * (-3 - k) + 6)


def check(k=5):
    def f(x, y):
        return 2 * (3 * x - 3 * y - (2 * x - (x - k * y))) + 2 * (3 * y - 4 * x)
    assert f(3, 7) == 3 * f(1, 0) + 7 * f(0, 1)
    return f(1, 0) * f(0, 1)

