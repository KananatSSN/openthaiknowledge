"""ข้อ 11 — 3A + B + C = 11x + 5y.

``check`` puts in x = y = 1; c is the 5 of C."""
PARAMS = {'c': 5}
ANSWER = 16
VARIANTS = [{'c': 2}]


def solve(c=5):
    return 3 * (3 - 1) + (4 + 3) + (-2 + c)


def check(c=5):
    def f(x, y):
        A, B, C = 3 * x - y, 4 * x + 3 * y, -2 * x + c * y
        return 2 * A - (B + 2 * C - (A + 2 * B)) + 3 * C
    return f(1, 0) + f(0, 1)

