"""ข้อ 11 — f(5) = 0 and f′(5) = 10, so g′(5) = (5² − 5)·10.

``check`` takes a difference quotient of g for one such f."""
PARAMS = {'d': 10}
ANSWER = 200
VARIANTS = [{'d': 7}]
TOL = 1e-6


def solve(d=10):
    return (5 ** 2 - 5) * d


def check(d=10):
    def g(x):
        return (x * x - x) * (d * (x - 5) + 3 * (x - 5) ** 2)
    h = 1e-5
    return (g(5 + h) - g(5 - h)) / 2 / h
