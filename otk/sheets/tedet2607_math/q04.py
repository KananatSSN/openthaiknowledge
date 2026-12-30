"""ข้อ 4 — a = −4 and b = −12.

``check`` reads the coefficients from values of the square; c is the 6."""
PARAMS = {'c': 6}
ANSWER = 8
VARIANTS = [{'c': 5}]


def solve(c=6):
    return -4 + 2 * c


def check(c=6):
    def f(x, y):
        return (2 * x - y + c) ** 2
    a = f(1, 1) - f(1, 0) - f(0, 1) + f(0, 0)
    b = (f(0, 1) - f(0, -1)) // 2
    return a - b

