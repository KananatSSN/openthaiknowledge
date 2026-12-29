"""ข้อ 34 — f′(1) = 2 and f(2) = 256 − 64.

``check`` evaluates along a sequence that tends to 1."""
PARAMS = {'m': 8, 'k': 6}
ANSWER = 192
TOL = 1e-5
VARIANTS = [{'k': 5}, {'m': 7}]


def solve(m=8, k=6):
    return (m - k) ** m - (m - k) ** k


def check(m=8, k=6):
    def f(x):
        return x ** m - x ** k
    a = 1 + 1 / 10 ** 9
    h = 1e-4
    slope = (f(a - 2 * h) - 8 * f(a - h) + 8 * f(a + h) - f(a + 2 * h)) / (12 * h)
    return f(slope)
