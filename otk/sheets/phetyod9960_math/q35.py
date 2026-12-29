"""ข้อ 35 — Near x = −1, f = 5(1 − 2x) − 2(4 − 3x²), f′ = −10 + 12x = −22, and 22² = 484.

``check`` differentiates numerically."""
PARAMS = {'p': 5}
ANSWER = 484
VARIANTS = [{'p': 4}]
TOL = 1e-4


def solve(p=5):
    return (-2 * p + 12 * -1) ** 2


def check(p=5):
    def f(x):
        return p * abs(2 * x - 1) - 2 * abs(3 * x * x - 4)
    h = 1e-6
    return ((f(-1 + h) - f(-1 - h)) / (2 * h)) ** 2
