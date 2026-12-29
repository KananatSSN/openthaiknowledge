"""ข้อ 33 — y = 2/3 + (16/3)/(3x − 2), y″ = 96/(3x − 2)³ and at x = 0 it is −12.

``check`` takes a second difference; n is the constant above."""
PARAMS = {'n': 4}
ANSWER = -12
VARIANTS = [{'n': 5}]
TOL = 1e-4


def solve(n=4):
    return (n + 4 / 3) * 18 / (-2) ** 3


def check(n=4):
    def y(x):
        return (2 * x + n) / (3 * x - 2)
    h = 1e-4
    return (y(h) - 2 * y(0) + y(-h)) / h ** 2
